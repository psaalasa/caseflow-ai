from datetime import datetime, timezone
from itertools import combinations
from typing import Any

from src.schemas import (
    PolicyCheck,
    PolicyCheckStatus,
    PolicyDecision,
    PolicyEvaluation,
)


def _parse_datetime(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None

    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)

        return parsed.astimezone(timezone.utc)
    except ValueError:
        return None


def _check(
    rule_id: str,
    status: PolicyCheckStatus,
    details: str,
    *sources: str,
) -> PolicyCheck:
    return PolicyCheck(
        rule_id=rule_id,
        status=status,
        details=details,
        evidence_sources=list(sources),
    )


def _is_duplicate_category(ticket: dict[str, Any]) -> bool:
    category = str(ticket.get("suspected_category", "")).upper()
    complaint = str(ticket.get("complaint_text", "")).lower()

    return (
        "DUP" in category
        or "duplicate charge" in complaint
        or "charged twice" in complaint
        or "two charges" in complaint
    )


def _is_completed_debit(transaction: dict[str, Any]) -> bool:
    return (
        str(transaction.get("transaction_status", "")).lower()
        == "completed"
        and transaction.get("debit_entry") is True
    )


def _transaction_key(transaction: dict[str, Any]) -> tuple | None:
    fields = (
        "customer_id",
        "merchant",
        "amount_gbp",
        "currency",
        "payment_method_id",
    )

    values = tuple(transaction.get(field) for field in fields)

    if any(value is None for value in values):
        return None

    if not isinstance(values[2], (int, float)) or values[2] <= 0:
        return None

    return values


def _find_duplicate_group(
    transactions: list[dict[str, Any]],
    customer_id: str,
) -> list[dict[str, Any]]:
    """Find the largest group whose completed debits are all within 10 minutes."""

    groups: dict[tuple, list[tuple[datetime, dict[str, Any]]]] = {}

    for transaction in transactions:
        if not _is_completed_debit(transaction):
            continue

        if transaction.get("customer_id") != customer_id:
            continue

        key = _transaction_key(transaction)
        transaction_date = _parse_datetime(
            transaction.get("transaction_date")
        )

        if key is None or transaction_date is None:
            continue

        groups.setdefault(key, []).append((transaction_date, transaction))

    best_group: list[dict[str, Any]] = []

    for records in groups.values():
        records.sort(key=lambda item: item[0])

        for start in range(len(records)):
            candidate = []

            for end in range(start, len(records)):
                if (
                    records[end][0] - records[start][0]
                ).total_seconds() > 600:
                    break

                candidate.append(records[end][1])

            if len(candidate) > len(best_group):
                best_group = candidate

    return best_group


def _find_possible_duplicate_pairs(
    transactions: list[dict[str, Any]],
    customer_id: str,
) -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Find matching completed debits that fall outside the 10-minute rule."""

    candidates = [
        transaction
        for transaction in transactions
        if (
            _is_completed_debit(transaction)
            and transaction.get("customer_id") == customer_id
            and _transaction_key(transaction) is not None
        )
    ]

    possible_pairs = []

    for first, second in combinations(candidates, 2):
        if _transaction_key(first) != _transaction_key(second):
            continue

        first_date = _parse_datetime(first.get("transaction_date"))
        second_date = _parse_datetime(second.get("transaction_date"))

        if first_date is None or second_date is None:
            continue

        gap_minutes = abs(
            (second_date - first_date).total_seconds()
        ) / 60

        if gap_minutes > 10:
            possible_pairs.append((first, second))

    return possible_pairs


def _find_merchant_order_evidence(
    merchant_orders: list[dict[str, Any]],
    transactions: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """Find a verified merchant record supporting one order for the group."""

    transaction_ids = {
        transaction.get("transaction_id")
        for transaction in transactions
    }

    if not transaction_ids or None in transaction_ids:
        return None

    first = transactions[0]
    expected_customer = first.get("customer_id")
    expected_merchant = first.get("merchant")
    expected_order_ref = first.get("merchant_order_reference")
    expected_amount = first.get("amount_gbp")
    expected_currency = first.get("currency")

    for order in merchant_orders:
        linked_ids = set(order.get("linked_transaction_ids") or [])
        items = order.get("items")

        if not transaction_ids.issubset(linked_ids):
            continue

        if order.get("customer_id") != expected_customer:
            continue

        if order.get("merchant") != expected_merchant:
            continue

        if order.get("merchant_order_reference") != expected_order_ref:
            continue

        if order.get("currency") != expected_currency:
            continue

        if order.get("order_total") != expected_amount:
            continue

        if order.get("merchant_response_status") != "Received":
            continue

        if order.get("verification_status") != "Verified":
            continue

        if not isinstance(items, list) or not items:
            continue

        valid_items = all(
            isinstance(item, dict)
            and isinstance(item.get("quantity"), int)
            and item["quantity"] > 0
            and isinstance(item.get("unit_price"), (int, float))
            for item in items
        )

        if not valid_items:
            continue

        total_quantity = sum(item["quantity"] for item in items)

        if (
            total_quantity == 1
            and order.get("fulfilment_status", "").lower() == "delivered"
        ):
            return order

    return None


def _required_approver(approval_value: float) -> str:
    if approval_value <= 50:
        return "Support Agent"
    if approval_value <= 250:
        return "Senior Agent"
    if approval_value <= 1000:
        return "Team Leader"
    return "Customer Care Manager + Finance Ops"


def _result(
    decision: PolicyDecision,
    checks: list[PolicyCheck],
    missing: list[str],
    duplicate_ids: list[str] | None = None,
    refundable_ids: list[str] | None = None,
    case_value: float | None = None,
    proposed_refund: float | None = None,
    previous_refunds: float | None = None,
    approval_value: float | None = None,
    required_approver: str | None = None,
) -> PolicyEvaluation:
    return PolicyEvaluation(
        category="duplicate_charge",
        decision=decision,
        approval_eligible=(
            decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
        ),
        duplicate_transaction_ids=duplicate_ids or [],
        refundable_transaction_ids=refundable_ids or [],
        case_value_gbp=case_value,
        proposed_refund_amount_gbp=proposed_refund,
        previous_approved_refunds_gbp=previous_refunds,
        approval_value_gbp=approval_value,
        required_approver=required_approver,
        checks=checks,
        missing_information=missing,
    )


def evaluate_duplicate_charge(
    ticket: dict[str, Any],
    customer: dict[str, Any],
    transactions: list[dict[str, Any]],
    merchant_orders: list[dict[str, Any]] | None = None,
) -> PolicyEvaluation:
    """
    Evaluate duplicate-charge evidence and refund policy requirements.

    This function does not approve or issue refunds.
    """

    if not _is_duplicate_category(ticket):
        return PolicyEvaluation(
            category="not_applicable",
            decision=PolicyDecision.NOT_APPLICABLE,
            approval_eligible=None,
        )

    merchant_orders = merchant_orders or []
    checks: list[PolicyCheck] = []
    missing: list[str] = []

    customer_id = customer.get("customer_id")
    group = _find_duplicate_group(transactions, customer_id)

    if len(group) < 2:
        possible_pairs = _find_possible_duplicate_pairs(
            transactions,
            customer_id,
        )

        if possible_pairs:
            first, second = possible_pairs[0]
            first_id = str(first.get("transaction_id", ""))
            second_id = str(second.get("transaction_id", ""))
            sources = (
                f"Transaction {first_id}",
                f"Transaction {second_id}",
            )

            first_date = _parse_datetime(first.get("transaction_date"))
            second_date = _parse_datetime(second.get("transaction_date"))
            gap = abs(
                (second_date - first_date).total_seconds()
            ) / 60

            checks.append(_check(
                "RFD-04.1",
                PolicyCheckStatus.FAIL,
                f"The matching completed debits occurred {gap:.0f} minutes "
                "apart, outside the 10-minute Duplicate Charge definition.",
                *sources,
            ))
            checks.append(_check(
                "DSP-03.1",
                PolicyCheckStatus.UNKNOWN,
                "This is a Possible Duplicate. The transactions require "
                "merchant-order investigation; they cannot be treated as "
                "a confirmed Duplicate Charge.",
                *sources,
            ))

            missing.append(
                "Obtain merchant order records for both transactions and "
                "follow DSP-03.2 to establish whether one or two orders "
                "were placed."
            )

            if first.get("dispute_hold") is True or second.get("dispute_hold") is True:
                checks.append(_check(
                    "DSP-04.4",
                    PolicyCheckStatus.FAIL,
                    "An active dispute hold is recorded. Do not refund while "
                    "the dispute remains open, subject to the specific "
                    "DSP-04.4 exception.",
                    *sources,
                ))

            return _result(
                PolicyDecision.AWAITING_EVIDENCE,
                checks,
                missing,
                duplicate_ids=[first_id, second_id],
            )

        checks.append(_check(
            "RFD-04.1",
            PolicyCheckStatus.UNKNOWN,
            "A qualifying group of at least two completed debit "
            "transactions could not be established.",
        ))
        missing.append(
            "Verify the completed debit records, customer, merchant, "
            "amount, currency, payment method and timestamps."
        )

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
        )

    group.sort(
        key=lambda transaction: _parse_datetime(
            transaction["transaction_date"]
        )
    )

    transaction_ids = [
        str(transaction.get("transaction_id"))
        for transaction in group
    ]
    sources = tuple(
        f"Transaction {transaction_id}"
        for transaction_id in transaction_ids
    )

    checks.append(_check(
        "RFD-04.1",
        PolicyCheckStatus.PASS,
        f"{len(group)} completed debit transactions match on customer, "
        "merchant, amount, currency and payment method, and all occurred "
        "within a ten-minute window.",
        *sources,
    ))

    merchant_order = _find_merchant_order_evidence(
        merchant_orders,
        group,
    )

    if merchant_order:
        merchant_source = (
            f"Merchant evidence {merchant_order.get('evidence_id')}"
        )
        checks.append(_check(
            "RFD-04.1-condition-4",
            PolicyCheckStatus.PASS,
            "Verified merchant evidence links the transactions to one "
            "order containing one item, with delivered fulfilment.",
            *sources,
            merchant_source,
        ))
    else:
        checks.append(_check(
            "RFD-04.1-condition-4",
            PolicyCheckStatus.UNKNOWN,
            "The available evidence does not establish one order or one "
            "item/service delivered.",
            *sources,
        ))
        missing.append(
            "Obtain a verified merchant order record, or qualifying Tier A "
            "NexaPay evidence establishing one order or one item/service."
        )

    # Financial calculations: linked transactions form one case.
    amounts = [transaction.get("amount_gbp") for transaction in group]

    if not all(
        isinstance(amount, (int, float)) and amount > 0
        for amount in amounts
    ):
        checks.append(_check(
            "RFD-09.2",
            PolicyCheckStatus.UNKNOWN,
            "The value of the linked transactions cannot be calculated.",
            *sources,
        ))
        missing.append("Confirm the amounts of all linked transactions.")
        case_value = None
        proposed_refund = None
        approval_value = None
        required_approver = None
    else:
        case_value = round(sum(amounts), 2)
        proposed_refund = round(sum(amounts[1:]), 2)

        previous_refunds = customer.get(
            "approved_refunds_last_30_days_gbp"
        )

        if (
            not isinstance(previous_refunds, (int, float))
            or previous_refunds < 0
        ):
            checks.append(_check(
                "RFD-09.2",
                PolicyCheckStatus.UNKNOWN,
                "Previous approved refunds in the rolling 30-day period "
                "are missing or invalid.",
                f"Customer {customer_id}",
            ))
            missing.append(
                "Confirm the customer's approved refunds in the rolling "
                "30-day period."
            )
            previous_refunds = None
            approval_value = None
            required_approver = None
        else:
            approval_value = round(
                max(case_value, previous_refunds + proposed_refund),
                2,
            )
            required_approver = _required_approver(approval_value)

            checks.append(_check(
                "RFD-09.2",
                PolicyCheckStatus.PASS,
                f"Case Value is £{case_value:.2f}; proposed refund is "
                f"£{proposed_refund:.2f}; previous approved refunds are "
                f"£{previous_refunds:.2f}; Approval Value is "
                f"£{approval_value:.2f}. Required authority: "
                f"{required_approver}.",
                *sources,
                f"Customer {customer_id}",
            ))

    # RFD-02.1: verification level is determined by Case Value.
    verification = str(
        customer.get("verification_level", "")
    ).lower()

    required_level = (
        "level 2"
        if case_value is not None and case_value > 250
        else "level 1"
    )

    verification_passed = (
        "pass" in verification
        and (
            "level 2" in verification
            or (
                required_level == "level 1"
                and "level 1" in verification
            )
        )
    )

    if verification_passed:
        checks.append(_check(
            "RFD-02.1",
            PolicyCheckStatus.PASS,
            f"Customer has passed {required_level.title()} verification, "
            f"as required for a Case Value of "
            f"£{case_value:.2f}.",
            f"Customer {customer_id}",
        ))
    else:
        checks.append(_check(
            "RFD-02.1",
            PolicyCheckStatus.UNKNOWN,
            f"{required_level.title()} verification is required for this "
            "Case Value, but the customer record does not establish it.",
            f"Customer {customer_id}",
        ))
        missing.append(
            f"Confirm that the customer has passed {required_level.title()} "
            "verification."
        )

    # RFD-02.1 / SEC-06: security deferral.
    indicators = customer.get("security_indicators")
    security_hold = customer.get("security_hold")

    if indicators or security_hold is True:
        checks.append(_check(
            "RFD-02.1-security",
            PolicyCheckStatus.FAIL,
            "A security indicator or security hold is present. Refund "
            "consideration must be deferred pending the required "
            "Financial Security Team clearance.",
            f"Customer {customer_id}",
        ))
    elif indicators == [] and security_hold is False:
        checks.append(_check(
            "RFD-02.1-security",
            PolicyCheckStatus.PASS,
            "No security indicator or security hold is recorded.",
            f"Customer {customer_id}",
        ))
    else:
        checks.append(_check(
            "RFD-02.1-security",
            PolicyCheckStatus.UNKNOWN,
            "Security status is incomplete.",
            f"Customer {customer_id}",
        ))
        missing.append("Confirm the customer's security status.")

    # RFD-02.1: prior refund, reversal, chargeback and dispute status.
    prior_resolution_failure = False
    prior_resolution_unknown = False
    active_dispute_hold = False

    for transaction in group:
        if (
            transaction.get("reversal_entry") is None
            or transaction.get("dispute_hold") is None
            or "refund_or_chargeback_status" not in transaction
        ):
            prior_resolution_unknown = True

        if transaction.get("dispute_hold") is True:
            active_dispute_hold = True

        refund_status = str(
            transaction.get("refund_or_chargeback_status") or ""
        ).strip().lower()

        if (
            transaction.get("reversal_entry") is True
            or refund_status not in (
                "",
                "none",
                "null",
                "not applicable",
            )
        ):
            prior_resolution_failure = True

    if prior_resolution_failure:
        checks.append(_check(
            "RFD-02.1-prior-resolution",
            PolicyCheckStatus.FAIL,
            "At least one linked transaction is recorded as reversed, "
            "refunded or charged back.",
            *sources,
        ))
    elif prior_resolution_unknown:
        checks.append(_check(
            "RFD-02.1-prior-resolution",
            PolicyCheckStatus.UNKNOWN,
            "Prior resolution status is incomplete.",
            *sources,
        ))
        missing.append(
            "Confirm that all linked transactions remain unrefunded, "
            "unreversed and not charged back."
        )
    else:
        checks.append(_check(
            "RFD-02.1-prior-resolution",
            PolicyCheckStatus.PASS,
            "No prior refund, reversal or chargeback is recorded.",
            *sources,
        ))

    if active_dispute_hold:
        checks.append(_check(
            "DSP-04.4",
            PolicyCheckStatus.UNKNOWN,
            "An active dispute hold exists. The DSP-04.4 confirmed-duplicate "
            "exception requires resolution by the case owner or Disputes "
            "Team; this system cannot establish that authorisation.",
            *sources,
        ))
        missing.append(
            "Obtain confirmation from the case owner or Disputes Team "
            "before proceeding under the DSP-04.4 exception."
        )

    # RFD-02.2: duplicate charge is a Category A NexaPay Error.
    submission_date = _parse_datetime(ticket.get("submission_date"))
    transaction_dates = [
        _parse_datetime(transaction.get("transaction_date"))
        for transaction in group
    ]

    if submission_date is None or any(
        date is None for date in transaction_dates
    ):
        checks.append(_check(
            "RFD-02.2",
            PolicyCheckStatus.UNKNOWN,
            "The transaction or complaint date is missing or invalid.",
            *sources,
            f"Ticket {ticket.get('ticket_id')}",
        ))
        missing.append(
            "Confirm the ledger completion dates and complaint submission date."
        )
    else:
        latest_transaction_date = max(transaction_dates)
        age_days = (submission_date - latest_transaction_date).days

        if 0 <= age_days <= 120:
            checks.append(_check(
                "RFD-02.2",
                PolicyCheckStatus.PASS,
                f"The complaint was submitted {age_days} days after the "
                "latest debit, within the 120-day Category A reporting window.",
                *sources,
                f"Ticket {ticket.get('ticket_id')}",
            ))
        else:
            checks.append(_check(
                "RFD-02.2",
                PolicyCheckStatus.FAIL,
                f"The complaint is outside the 120-day reporting window "
                f"(calculated age: {age_days} days).",
                *sources,
                f"Ticket {ticket.get('ticket_id')}",
            ))

    statuses = {check.status for check in checks}

    if PolicyCheckStatus.FAIL in statuses:
        security_failure = any(
            check.rule_id == "RFD-02.1-security"
            and check.status == PolicyCheckStatus.FAIL
            for check in checks
        )

        decision = (
            PolicyDecision.ESCALATED
            if security_failure
            else PolicyDecision.NOT_ELIGIBLE
        )
    elif PolicyCheckStatus.UNKNOWN in statuses:
        decision = PolicyDecision.AWAITING_EVIDENCE
    else:
        decision = PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL

    refundable_ids = (
        transaction_ids[1:]
        if decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
        else []
    )

    return _result(
        decision=decision,
        checks=checks,
        missing=missing,
        duplicate_ids=transaction_ids,
        refundable_ids=refundable_ids,
        case_value=case_value,
        proposed_refund=proposed_refund,
        previous_refunds=previous_refunds if amounts and all(
            isinstance(amount, (int, float)) and amount > 0
            for amount in amounts
        ) else None,
        approval_value=approval_value,
        required_approver=required_approver,
    )