
from datetime import datetime, timezone
from typing import Any

from src.schemas import (
    PolicyCheck,
    PolicyCheckStatus,
    PolicyDecision,
    PolicyEvaluation,
)


def _normalise(value: Any) -> str:
    if value is None:
        return ""
    return " ".join(str(value).strip().lower().split())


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


def _is_subscription_ticket(ticket: dict[str, Any]) -> bool:
    category = _normalise(ticket.get("suspected_category")).upper()

    complaint = " ".join(
        (
            _normalise(ticket.get("complaint_text")),
            _normalise(ticket.get("complaint")),
            _normalise(ticket.get("issue_description")),
        )
    )

    return (
        "SUB" in category
        or any(
            phrase in complaint
            for phrase in (
                "subscription",
                "plan renewed",
                "plan renewal",
                "renewal",
                "trial conversion",
                "trial converted",
            )
        )
    )


def _required_approver(approval_value: float) -> str:
    if approval_value <= 50:
        return "Support Agent"
    if approval_value <= 250:
        return "Senior Agent"
    if approval_value <= 1000:
        return "Team Leader"
    return "Customer Care Manager + Finance Ops"


def _find_latest_renewal(
    transactions: list[dict[str, Any]],
    customer_id: str,
    submission_date: datetime,
) -> dict[str, Any] | None:
    candidates = []

    for transaction in transactions:
        if transaction.get("customer_id") != customer_id:
            continue

        transaction_type = _normalise(
            transaction.get("transaction_type")
        )

        if "renewal" not in transaction_type:
            continue

        transaction_status = _normalise(
            transaction.get("transaction_status")
        )

        if transaction_status not in ("completed", "failed"):
            continue

        if transaction.get("debit_entry") is not True:
            continue

        transaction_date = _parse_datetime(
            transaction.get("transaction_date")
        )

        if transaction_date is None or transaction_date > submission_date:
            continue

        candidates.append((transaction_date, transaction))

    if not candidates:
        return None

    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1]


def _notice_status(notification_log: Any) -> str:
    """
    Returns: sent, absent, not_required, or unknown.
    """
    text = _normalise(notification_log)

    if not text:
        return "unknown"

    not_required_phrases = (
        "renewal notice not required",
        "notice not required",
        "notification not required",
        "no notice required",
    )

    if any(phrase in text for phrase in not_required_phrases):
        return "not_required"

    absence_phrases = (
        "no annual renewal notice",
        "no renewal notice",
        "no notice sent",
        "no notification sent",
        "no notice found",
        "notice was not sent",
        "notice was never sent",
        "notice not sent",
        "notice is absent",
        "notice absent",
        "notification was not sent",
        "notification was never sent",
        "notification not sent",
        "notification absent",
    )

    if any(phrase in text for phrase in absence_phrases):
        return "absent"

    sent_phrases = (
        "notice sent",
        "notice logged",
        "notification sent",
        "notification logged",
    )

    if any(phrase in text for phrase in sent_phrases):
        return "sent"

    return "unknown"


def _verification_status(
    verification: Any,
    required_level: str,
) -> str:
    """
    Returns: pass, fail, or unknown.
    """
    value = _normalise(verification)

    if not value:
        return "unknown"

    failure_phrases = (
        "not passed",
        "not verified",
        "verification failed",
        "failed",
    )

    if any(phrase in value for phrase in failure_phrases):
        return "fail"

    if required_level == "level 2":
        if "level 2 passed" in value or "level 2 verified" in value:
            return "pass"
        return "unknown"

    if any(
        phrase in value
        for phrase in (
            "level 1 passed",
            "level 1 verified",
            "level 2 passed",
            "level 2 verified",
        )
    ):
        return "pass"

    return "unknown"


def _security_status(
    customer: dict[str, Any],
    transaction: dict[str, Any],
) -> str:
    """
    Returns: clear, hold, or unknown.
    """
    if customer.get("security_hold") is True:
        return "hold"

    if transaction.get("security_indicator") is True:
        return "hold"

    if customer.get("security_indicators"):
        return "hold"

    if transaction.get("security_indicator_ids"):
        return "hold"

    customer_security_known = (
        "security_hold" in customer
        and "security_indicators" in customer
    )

    transaction_security_known = (
        "security_indicator" in transaction
        and "security_indicator_ids" in transaction
    )

    if not customer_security_known or not transaction_security_known:
        return "unknown"

    if customer.get("security_hold") is not False:
        return "unknown"

    if customer.get("security_indicators") != []:
        return "unknown"

    if transaction.get("security_indicator") is not False:
        return "unknown"

    if transaction.get("security_indicator_ids") != []:
        return "unknown"

    return "clear"


def _result(
    decision: PolicyDecision,
    checks: list[PolicyCheck],
    missing: list[str],
    transaction_id: str | None = None,
    case_value: float | None = None,
    proposed_refund: float | None = None,
    previous_refunds: float | None = None,
    approval_value: float | None = None,
    required_approver: str | None = None,
) -> PolicyEvaluation:
    eligible = decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL

    return PolicyEvaluation(
        category=(
            "not_applicable"
            if decision == PolicyDecision.NOT_APPLICABLE
            else "subscription_billing"
        ),
        decision=decision,
        approval_eligible=eligible,
        refundable_transaction_ids=(
            [transaction_id]
            if eligible and transaction_id
            else []
        ),
        case_value_gbp=case_value,
        proposed_refund_amount_gbp=proposed_refund,
        previous_approved_refunds_gbp=previous_refunds,
        approval_value_gbp=approval_value,
        required_approver=required_approver,
        checks=checks,
        missing_information=missing,
    )


def evaluate_subscription_billing(
    ticket: dict[str, Any],
    customer: dict[str, Any],
    transactions: list[dict[str, Any]],
) -> PolicyEvaluation:
    """
    Deterministically assess NexaPay subscription renewal complaints.

    This function evaluates policy eligibility only. It never approves,
    initiates or issues a refund.
    """
    if not _is_subscription_ticket(ticket):
        return PolicyEvaluation(
            category="not_applicable",
            decision=PolicyDecision.NOT_APPLICABLE,
            approval_eligible=None,
        )

    checks: list[PolicyCheck] = []
    missing: list[str] = []

    customer_id = customer.get("customer_id")
    ticket_id = ticket.get("ticket_id")

    ticket_source = f"Ticket {ticket_id}"
    customer_source = f"Customer {customer_id}"

    submission_date = _parse_datetime(
        ticket.get("submission_date")
    )

    if submission_date is None:
        checks.append(
            _check(
                "SUB-04.1",
                PolicyCheckStatus.UNKNOWN,
                "The complaint submission date is missing or invalid.",
                ticket_source,
            )
        )
        missing.append("Confirm the complaint submission date.")

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
        )

    transaction = _find_latest_renewal(
        transactions,
        customer_id,
        submission_date,
    )

    if transaction is None:
        checks.append(
            _check(
                "SUB-04.1",
                PolicyCheckStatus.UNKNOWN,
                (
                    "No relevant completed or failed subscription "
                    "renewal with a recorded debit could be identified."
                ),
                customer_source,
                ticket_source,
            )
        )
        missing.append(
            "Confirm the relevant subscription renewal and debit "
            "in the transaction ledger."
        )

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
        )

    transaction_id = str(
        transaction.get("transaction_id", "")
    )

    transaction_source = f"Transaction {transaction_id}"
    sources = (
        ticket_source,
        customer_source,
        transaction_source,
    )

    transaction_date = _parse_datetime(
        transaction.get("transaction_date")
    )

    amount = transaction.get("amount_gbp")

    if (
        not isinstance(amount, (int, float))
        or isinstance(amount, bool)
        or amount <= 0
    ):
        checks.append(
            _check(
                "SUB-04.1",
                PolicyCheckStatus.UNKNOWN,
                "The renewal amount is missing or invalid.",
                transaction_source,
            )
        )
        missing.append("Confirm the renewal amount in the ledger.")

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
            transaction_id=transaction_id,
        )

    amount = round(float(amount), 2)

    if transaction_date is None:
        checks.append(
            _check(
                "SUB-04.1",
                PolicyCheckStatus.UNKNOWN,
                "The transaction date is missing or invalid.",
                transaction_source,
            )
        )
        missing.append("Confirm the renewal transaction date.")

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
            transaction_id=transaction_id,
            case_value=amount,
        )

    transaction_status = _normalise(
        transaction.get("transaction_status")
    )

    checks.append(
        _check(
            "SUB-04.1",
            PolicyCheckStatus.PASS,
            (
                f"{transaction_status.title()} NexaPay subscription "
                f"renewal {transaction_id} identified for £{amount:.2f}."
            ),
            *sources,
        )
    )

    # Identify NexaPay-managed plans without treating every merchant
    # transaction processed through NexaPay as a NexaPay Plan.
    subscription_status = _normalise(
        customer.get("subscription_status")
    )

    transaction_type = _normalise(
        transaction.get("transaction_type")
    )

    merchant = _normalise(transaction.get("merchant"))

    known_nexapay_plans = (
        "nexapay plus",
        "nexapay essentials",
    )

    merchant_identifies_plan = any(
        plan in merchant for plan in known_nexapay_plans
    )

    customer_identifies_plan = any(
        plan in subscription_status
        for plan in known_nexapay_plans
    )

    if merchant and not merchant_identifies_plan:
        is_nexapay_plan = False
    else:
        is_nexapay_plan = (
            merchant_identifies_plan
            or (
                customer_identifies_plan
                and "nexapay plan" in transaction_type
            )
        )

    if not is_nexapay_plan:
        checks.append(
            _check(
                "SUB-04.6",
                PolicyCheckStatus.NOT_APPLICABLE,
                (
                    "The available records do not establish a "
                    "NexaPay-managed plan. SUB-04 refund conditions "
                    "cannot be applied to this transaction. "
                    "Merchant Subscription complaints must follow "
                    "the RFD-02.3 process."
                ),
                *sources,
            )
        )

        return _result(
            PolicyDecision.NOT_APPLICABLE,
            checks,
            [
                "Route the complaint through the applicable Merchant Subscription process."
            ],
            transaction_id=transaction_id,
            case_value=amount,
        )

    # Security controls take precedence over refund eligibility.
    security = _security_status(customer, transaction)

    if security == "hold":
        checks.append(
            _check(
                "SEC-06",
                PolicyCheckStatus.FAIL,
                (
                    "A security indicator or hold is present. "
                    "Refund consideration must be deferred pending "
                    "security clearance."
                ),
                customer_source,
                transaction_source,
            )
        )

        return _result(
            PolicyDecision.ESCALATED,
            checks,
            [
                "Resolve the security hold or indicator through SEC-06 before considering a refund."
            ],
            transaction_id=transaction_id,
            case_value=amount,
        )

    if security == "unknown":
        checks.append(
            _check(
                "SEC-06",
                PolicyCheckStatus.UNKNOWN,
                "The customer or transaction security status is incomplete.",
                customer_source,
                transaction_source,
            )
        )
        missing.append(
            "Confirm the customer's and transaction's security status."
        )
    else:
        checks.append(
            _check(
                "SEC-06",
                PolicyCheckStatus.PASS,
                "No customer or transaction security indicators or holds are recorded.",
                customer_source,
                transaction_source,
            )
        )

    # Verification is based on case value.
    required_level = "level 2" if amount > 250 else "level 1"

    verification = _verification_status(
        customer.get("verification_level"),
        required_level,
    )

    if verification == "fail":
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.FAIL,
                (
                    f"The recorded verification does not establish "
                    f"the required {required_level.title()} level."
                ),
                customer_source,
            )
        )

        return _result(
            PolicyDecision.ESCALATED,
            checks,
            [
                "Resolve the verification failure through the applicable account security procedure."
            ],
            transaction_id=transaction_id,
            case_value=amount,
        )

    if verification == "unknown":
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.UNKNOWN,
                (
                    f"{required_level.title()} verification is required, "
                    "but the customer record does not establish it."
                ),
                customer_source,
            )
        )
        missing.append(
            f"Confirm that the customer has passed {required_level.title()} verification."
        )
    else:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.PASS,
                f"Customer has passed {required_level.title()} verification.",
                customer_source,
            )
        )

    # Prior resolution checks.
    reversal = transaction.get("reversal_entry")

    if reversal is True:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.FAIL,
                "The renewal transaction has already been reversed.",
                transaction_source,
            )
        )
    elif reversal is not False:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.UNKNOWN,
                "The reversal status is missing or incomplete.",
                transaction_source,
            )
        )
        missing.append("Confirm that the renewal has not been reversed.")
    else:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.PASS,
                "No reversal is recorded for the renewal.",
                transaction_source,
            )
        )

    refund_status = _normalise(
        transaction.get("refund_or_chargeback_status")
    )

    if refund_status in ("none", "not applicable", "no"):
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.PASS,
                "No previous refund or chargeback is recorded.",
                transaction_source,
            )
        )
    elif refund_status:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.FAIL,
                (
                    "The transaction has an existing refund or "
                    f"chargeback status: {refund_status}."
                ),
                transaction_source,
            )
        )
    else:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.UNKNOWN,
                "Prior refund or chargeback status is missing.",
                transaction_source,
            )
        )
        missing.append(
            "Confirm that the renewal has not already been refunded or charged back."
        )

    dispute_hold = transaction.get("dispute_hold")

    if dispute_hold is True:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.FAIL,
                "An active dispute hold is recorded.",
                transaction_source,
            )
        )
    elif dispute_hold is not False:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.UNKNOWN,
                "The dispute-hold status is missing.",
                transaction_source,
            )
        )
        missing.append("Confirm whether a dispute hold is active.")
    else:
        checks.append(
            _check(
                "RFD-02.1",
                PolicyCheckStatus.PASS,
                "No active dispute hold is recorded.",
                transaction_source,
            )
        )

    # Calculate the complaint age in calendar days.
    age_days = (
        submission_date.date() - transaction_date.date()
    ).days

    if age_days < 0:
        checks.append(
            _check(
                "SUB-04.1",
                PolicyCheckStatus.FAIL,
                "The complaint predates the renewal transaction.",
                *sources,
            )
        )
    else:
        checks.append(
            _check(
                "SUB-04.1",
                PolicyCheckStatus.PASS,
                (
                    f"The complaint was submitted {age_days} "
                    "calendar days after the renewal."
                ),
                *sources,
            )
        )

    # RFD-08.2: NexaPay Plan charges require the subscription record
    # and usage log. SUB-04.3 still allows a refund regardless of usage,
    # but the usage evidence itself must be available.
    if subscription_status:
        checks.append(
            _check(
                "RFD-08.2",
                PolicyCheckStatus.PASS,
                "A customer subscription record is available.",
                customer_source,
            )
        )
    else:
        checks.append(
            _check(
                "RFD-08.2",
                PolicyCheckStatus.UNKNOWN,
                "The customer subscription record is missing.",
                customer_source,
            )
        )
        missing.append("Confirm the NexaPay Plan subscription record.")

    usage_recorded = transaction.get(
        "usage_recorded_after_charge"
    )

    if isinstance(usage_recorded, bool):
        checks.append(
            _check(
                "RFD-08.2",
                PolicyCheckStatus.PASS,
                "A usage-log result is available.",
                transaction_source,
            )
        )
    else:
        checks.append(
            _check(
                "RFD-08.2",
                PolicyCheckStatus.UNKNOWN,
                "The usage log is missing or inconclusive.",
                transaction_source,
            )
        )
        missing.append("Obtain the NexaPay Plan usage log.")

    notice = _notice_status(
        transaction.get("notification_log")
    )

    if notice == "unknown":
        checks.append(
            _check(
                "RFD-08.2",
                PolicyCheckStatus.UNKNOWN,
                "The notification log is missing or inconclusive.",
                transaction_source,
            )
        )
        missing.append("Obtain the Tier A renewal notification log.")
    else:
        checks.append(
            _check(
                "RFD-08.2",
                PolicyCheckStatus.PASS,
                f"The notification log is available; status: {notice}.",
                transaction_source,
            )
        )

    # Do not make a refund decision until the required evidence
    # and preconditions have been established.
    if missing:
        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
            transaction_id=transaction_id,
            case_value=amount,
        )

    if age_days < 0:
        return _result(
            PolicyDecision.NOT_ELIGIBLE,
            checks,
            missing,
            transaction_id=transaction_id,
            case_value=amount,
        )

    # Determine annual or monthly plan.
    plan_description = " ".join(
        (
            subscription_status,
            transaction_type,
            merchant,
        )
    )

    is_annual = "annual" in plan_description
    is_monthly = "monthly" in plan_description

    if not is_annual and not is_monthly:
        checks.append(
            _check(
                "SUB-02.3",
                PolicyCheckStatus.UNKNOWN,
                "The subscription billing frequency cannot be established.",
                customer_source,
                transaction_source,
            )
        )

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            ["Confirm whether the NexaPay Plan is annual or monthly."],
            transaction_id=transaction_id,
            case_value=amount,
        )

    # A cancellation before renewal may qualify under SUB-04.2.
    # Do not assume that a cancellation did or did not happen if the
    # ticket explicitly raises it but its timestamp is unavailable.
    cancellation_text = " ".join(
        (
            _normalise(ticket.get("complaint_text")),
            _normalise(ticket.get("complaint")),
            _normalise(ticket.get("issue_description")),
            _normalise(ticket.get("scenario_note")),
        )
    )

    cancellation_phrases = (
        "cancelled before renewal",
        "cancelled before the renewal",
        "cancellation before renewal",
        "stop future payments request",
        "requested cancellation before",
        "cancelled before the charge",
    )

    if any(
        phrase in cancellation_text
        for phrase in cancellation_phrases
    ):
        checks.append(
            _check(
                "SUB-04.2",
                PolicyCheckStatus.UNKNOWN,
                (
                    "A possible pre-renewal cancellation is mentioned, "
                    "but the available records do not establish its "
                    "timestamp against the SUB-03.2 cut-off."
                ),
                ticket_source,
            )
        )

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            [
                "Verify the cancellation request timestamp against the SUB-03.2 cut-off."
            ],
            transaction_id=transaction_id,
            case_value=amount,
        )

    notification_text = _normalise(
        transaction.get("notification_log")
    )

    monthly_notice_required = (
        is_monthly
        and any(
            phrase in notification_text
            for phrase in (
                "price change",
                "price increased",
                "changed price",
                "trial conversion",
                "trial converted",
            )
        )
    )

    policy_refund = False

    # SUB-04.3: missing required notice, within 30 calendar days.
    if is_annual and notice == "absent":
        checks.append(
            _check(
                "SUB-02.3",
                PolicyCheckStatus.PASS,
                "The required annual renewal notice was not recorded.",
                transaction_source,
            )
        )

        if age_days <= 30:
            policy_refund = True
            checks.append(
                _check(
                    "SUB-04.3",
                    PolicyCheckStatus.PASS,
                    (
                        "The required annual renewal notice was not sent. "
                        "The complaint is within 30 calendar days. "
                        "Usage does not remove eligibility under this condition."
                    ),
                    transaction_source,
                )
            )
        else:
            checks.append(
                _check(
                    "SUB-04.5",
                    PolicyCheckStatus.FAIL,
                    "The complaint is outside the 30-calendar-day window.",
                    transaction_source,
                )
            )

    elif monthly_notice_required and notice == "absent":
        checks.append(
            _check(
                "SUB-02.3",
                PolicyCheckStatus.PASS,
                "A monthly price change or trial conversion required notice.",
                transaction_source,
            )
        )

        if age_days <= 30:
            policy_refund = True
            checks.append(
                _check(
                    "SUB-04.3",
                    PolicyCheckStatus.PASS,
                    (
                        "The required monthly notice was not sent "
                        "and the complaint is within 30 calendar days."
                    ),
                    transaction_source,
                )
            )
        else:
            checks.append(
                _check(
                    "SUB-04.5",
                    PolicyCheckStatus.FAIL,
                    "The complaint is outside the 30-calendar-day window.",
                    transaction_source,
                )
            )

    else:
        # SUB-02.3: unchanged monthly renewals do not require notice.
        if is_monthly and notice == "not_required":
            checks.append(
                _check(
                    "SUB-02.3",
                    PolicyCheckStatus.PASS,
                    (
                        "The monthly renewal was at an unchanged price; "
                        "advance notice was not required."
                    ),
                    transaction_source,
                )
            )

        elif notice == "sent":
            checks.append(
                _check(
                    "SUB-02.3",
                    PolicyCheckStatus.PASS,
                    "The notification log records a notice sent.",
                    transaction_source,
                )
            )

        elif is_annual:
            checks.append(
                _check(
                    "SUB-02.3",
                    PolicyCheckStatus.UNKNOWN,
                    "The annual notification log does not establish whether the required notice was sent.",
                    transaction_source,
                )
            )

            return _result(
                PolicyDecision.AWAITING_EVIDENCE,
                checks,
                [
                    "Clarify whether the required annual renewal notice was sent."
                ],
                transaction_id=transaction_id,
                case_value=amount,
            )

        else:
            checks.append(
                _check(
                    "SUB-02.3",
                    PolicyCheckStatus.UNKNOWN,
                    "It is unclear whether the monthly renewal required notice.",
                    transaction_source,
                )
            )

            return _result(
                PolicyDecision.AWAITING_EVIDENCE,
                checks,
                [
                    "Confirm whether the monthly renewal involved a price change or trial conversion."
                ],
                transaction_id=transaction_id,
                case_value=amount,
            )

        # SUB-04.4: complaint within 7 days and no usage.
        if age_days <= 7 and usage_recorded is False:
            policy_refund = True

            checks.append(
                _check(
                    "SUB-04.4",
                    PolicyCheckStatus.PASS,
                    (
                        "The complaint was received within 7 calendar "
                        "days and no usage was recorded after the charge."
                    ),
                    transaction_source,
                )
            )

        else:
            checks.append(
                _check(
                    "SUB-04.5",
                    PolicyCheckStatus.FAIL,
                    (
                        "The complaint does not meet SUB-04.4: "
                        "more than 7 calendar days have passed, "
                        "or usage was recorded after the charge."
                    ),
                    transaction_source,
                )
            )

    # Determine policy eligibility.
    if any(
        check.status == PolicyCheckStatus.FAIL
        for check in checks
    ):
        decision = PolicyDecision.NOT_ELIGIBLE

    elif any(
        check.status == PolicyCheckStatus.UNKNOWN
        for check in checks
    ):
        decision = PolicyDecision.AWAITING_EVIDENCE

    elif policy_refund:
        decision = PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL

    else:
        decision = PolicyDecision.NOT_ELIGIBLE

    # RFD-09.2: Approval Value is the greater of:
    # (a) Case Value; and
    # (b) previous approved refunds in the rolling 30 days,
    #     including the refund now being considered.
    previous_refunds = customer.get(
        "approved_refunds_last_30_days_gbp"
    )

    if (
        not isinstance(previous_refunds, (int, float))
        or isinstance(previous_refunds, bool)
        or previous_refunds < 0
    ):
        checks.append(
            _check(
                "SUB-07",
                PolicyCheckStatus.UNKNOWN,
                (
                    "Previous approved refunds in the rolling "
                    "30-day period are missing or invalid."
                ),
                customer_source,
            )
        )

        missing.append(
            "Confirm the customer's approved refunds in the rolling 30 calendar days."
        )

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
            transaction_id=transaction_id,
            case_value=amount,
        )

    previous_refunds = round(float(previous_refunds), 2)

    proposed_refund = amount if policy_refund else 0.0

    approval_value = round(
        max(
            amount,
            previous_refunds + proposed_refund,
        ),
        2,
    )

    approver = _required_approver(approval_value)

    checks.append(
        _check(
            "SUB-07",
            PolicyCheckStatus.PASS,
            (
                f"Case Value is £{amount:.2f}; previous approved "
                f"refunds are £{previous_refunds:.2f}; Approval "
                f"Value is £{approval_value:.2f}. "
                f"Required authority: {approver}."
            ),
            customer_source,
            transaction_source,
        )
    )

    return _result(
        decision=decision,
        checks=checks,
        missing=missing,
        transaction_id=transaction_id,
        case_value=amount,
        proposed_refund=(
            amount
            if decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
            else None
        ),
        previous_refunds=previous_refunds,
        approval_value=approval_value,
        required_approver=(
            approver
            if decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
            else (
                "Support Agent"
                if decision == PolicyDecision.NOT_ELIGIBLE
                and any(
                    check.rule_id == "SUB-04.5"
                    and check.status == PolicyCheckStatus.FAIL
                    for check in checks
                )
                else None
            )
        ),
    )
