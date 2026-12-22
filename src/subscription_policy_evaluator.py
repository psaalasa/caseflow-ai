
from datetime import datetime, timezone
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


def _is_subscription_ticket(ticket: dict[str, Any]) -> bool:
    category = str(ticket.get("suspected_category", "")).upper()
    complaint = str(ticket.get("complaint_text", "")).lower()

    return (
        "SUB" in category
        or "subscription" in complaint
        or "plan renewed" in complaint
        or "renewal" in complaint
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

        transaction_type = str(
            transaction.get("transaction_type", "")
        ).lower()

        if "renewal" not in transaction_type:
            continue

        if (
            str(transaction.get("transaction_status", "")).lower()
            != "completed"
            or transaction.get("debit_entry") is not True
        ):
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
    Interpret explicit notification-log statements.

    Returns: sent, absent, or unknown.
    """
    if not isinstance(notification_log, str):
        return "unknown"

    text = " ".join(notification_log.lower().split())

    if not text:
        return "unknown"

    # Check negative statements before positive statements.
    # This prevents "No notice sent" from matching "notice sent".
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
        category="subscription_billing",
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

    submission_date = _parse_datetime(ticket.get("submission_date"))

    if submission_date is None:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.UNKNOWN,
            "The complaint submission date is missing or invalid.",
            ticket_source,
        ))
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
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.UNKNOWN,
            "No relevant completed subscription renewal could be "
            "identified before the complaint date.",
            customer_source,
            ticket_source,
        ))
        missing.append(
            "Confirm the relevant completed subscription renewal "
            "in the transaction ledger."
        )

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
        )

    transaction_id = str(transaction.get("transaction_id", ""))
    transaction_source = f"Transaction {transaction_id}"
    sources = (ticket_source, customer_source, transaction_source)

    transaction_date = _parse_datetime(
        transaction.get("transaction_date")
    )

    amount = transaction.get("amount_gbp")

    if (
        not isinstance(amount, (int, float))
        or isinstance(amount, bool)
        or amount <= 0
    ):
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.UNKNOWN,
            "The renewal amount is missing or invalid.",
            transaction_source,
        ))
        missing.append("Confirm the renewal amount in the ledger.")

        return _result(
            PolicyDecision.AWAITING_EVIDENCE,
            checks,
            missing,
            transaction_id=transaction_id,
        )

    amount = round(float(amount), 2)

    checks.append(_check(
        "SUB-04.1",
        PolicyCheckStatus.PASS,
        f"Completed NexaPay subscription renewal {transaction_id} "
        f"identified for £{amount:.2f}.",
        *sources,
    ))

    # The evaluator currently supports NexaPay subscriptions only.
    subscription_status = str(
        customer.get("subscription_status", "")
    ).lower()

    transaction_type = str(
        transaction.get("transaction_type", "")
    ).lower()

    if (
        "nexapay" not in subscription_status
        and "nexapay" not in transaction_type
    ):
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.NOT_APPLICABLE,
            "The available records do not establish that this is a "
            "NexaPay-managed subscription.",
            *sources,
        ))

        return _result(
            PolicyDecision.NOT_APPLICABLE,
            checks,
            missing,
            transaction_id=transaction_id,
        )

    # Security controls take precedence over refund eligibility.
    indicators = customer.get("security_indicators")
    security_hold = customer.get("security_hold")

    if indicators or security_hold is True:
        checks.append(_check(
            "SEC-06",
            PolicyCheckStatus.FAIL,
            "A security indicator or hold is present. Refund "
            "consideration must be deferred pending security clearance.",
            customer_source,
        ))

        return _result(
            PolicyDecision.ESCALATED,
            checks,
            missing,
            transaction_id=transaction_id,
            case_value=amount,
        )

    if indicators != [] or security_hold is not False:
        checks.append(_check(
            "SEC-06",
            PolicyCheckStatus.UNKNOWN,
            "The customer's security status is incomplete.",
            customer_source,
        ))
        missing.append("Confirm the customer's security status.")

    else:
        checks.append(_check(
            "SEC-06",
            PolicyCheckStatus.PASS,
            "No security indicators or security hold are recorded.",
            customer_source,
        ))

    # Verification is based on the case value.
    verification = str(
        customer.get("verification_level", "")
    ).lower()

    required_level = "level 2" if amount > 250 else "level 1"

    verification_passed = (
        "pass" in verification
        and required_level in verification
    )

    if verification_passed:
        checks.append(_check(
            "RFD-02.1",
            PolicyCheckStatus.PASS,
            f"Customer has passed {required_level.title()} verification.",
            customer_source,
        ))
    else:
        checks.append(_check(
            "RFD-02.1",
            PolicyCheckStatus.UNKNOWN,
            f"{required_level.title()} verification is required, "
            "but the customer record does not establish it.",
            customer_source,
        ))
        missing.append(
            f"Confirm that the customer has passed "
            f"{required_level.title()} verification."
        )

    # Prior resolution checks.
    if transaction.get("reversal_entry") is True:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.FAIL,
            "The renewal transaction has already been reversed.",
            transaction_source,
        ))
    elif transaction.get("reversal_entry") is not False:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.UNKNOWN,
            "The reversal status is missing or incomplete.",
            transaction_source,
        ))
        missing.append("Confirm the renewal has not been reversed.")

    refund_status = str(
        transaction.get("refund_or_chargeback_status", "")
    ).strip().lower()

    if refund_status not in ("none", "not applicable", ""):
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.FAIL,
            "The transaction has an existing refund or chargeback status.",
            transaction_source,
        ))
    elif "refund_or_chargeback_status" not in transaction:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.UNKNOWN,
            "Prior refund or chargeback status is missing.",
            transaction_source,
        ))
        missing.append(
            "Confirm that the renewal has not already been refunded "
            "or charged back."
        )
    else:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.PASS,
            "No previous refund or chargeback is recorded.",
            transaction_source,
        ))

    if transaction.get("dispute_hold") is True:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.FAIL,
            "An active dispute hold is recorded. Do not refund while "
            "the dispute remains open.",
            transaction_source,
        ))
    elif transaction.get("dispute_hold") is not False:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.UNKNOWN,
            "The dispute-hold status is missing.",
            transaction_source,
        ))
        missing.append("Confirm whether a dispute hold is active.")
    else:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.PASS,
            "No active dispute hold is recorded.",
            transaction_source,
        ))

    # Calculate reporting age in calendar days.
    age_days = (submission_date.date() - transaction_date.date()).days

    if age_days < 0:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.FAIL,
            "The complaint predates the renewal transaction.",
            *sources,
        ))
    else:
        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.PASS,
            f"The complaint was submitted {age_days} calendar days "
            "after the renewal.",
            *sources,
        ))

    # Determine the renewal type and applicable notice requirements.
    is_annual = (
        "annual" in transaction_type
        or "annual" in subscription_status
    )

    notice = _notice_status(transaction.get("notification_log"))
    usage_recorded = transaction.get("usage_recorded_after_charge")

    policy_refund = False
    refund_reason = ""

    if age_days < 0:
        pass

    elif is_annual and notice == "absent":
        # SUB-02.3: annual notice required 14 days before renewal.
        # SUB-04.3: missing required notice, reported within 30 days.
        if age_days <= 30:
            policy_refund = True
            refund_reason = (
                "The annual renewal notification log confirms that "
                "the required 14-day notice was absent. The complaint "
                "was made within the 30-day reporting window."
            )
            checks.append(_check(
                "SUB-04.3",
                PolicyCheckStatus.PASS,
                refund_reason,
                transaction_source,
            ))
        else:
            checks.append(_check(
                "SUB-04.5",
                PolicyCheckStatus.FAIL,
                "The missing annual renewal notice was reported outside "
                "the 30-day reporting window.",
                transaction_source,
            ))

    elif is_annual and notice == "unknown":
        checks.append(_check(
            "SUB-02.3",
            PolicyCheckStatus.UNKNOWN,
            "The annual renewal notification log does not establish "
            "whether the required 14-day notice was sent.",
            transaction_source,
        ))
        missing.append(
            "Obtain the annual renewal notification log and verify "
            "whether notice was sent at least 14 calendar days before "
            "the renewal."
        )

    elif notice == "sent":
        if usage_recorded is False and age_days <= 7:
            policy_refund = True
            refund_reason = (
                "Notice was recorded, the complaint was made within "
                "7 days, and no post-renewal usage is recorded."
            )
            checks.append(_check(
                "SUB-04.4",
                PolicyCheckStatus.PASS,
                refund_reason,
                transaction_source,
            ))
        elif usage_recorded is True:
            checks.append(_check(
                "SUB-04.5",
                PolicyCheckStatus.FAIL,
                "Post-renewal usage is recorded. The conditions for "
                "the 7-day unused-service refund route are not met.",
                transaction_source,
            ))
        elif age_days > 7:
            checks.append(_check(
                "SUB-04.5",
                PolicyCheckStatus.FAIL,
                "The complaint was made more than 7 days after a "
                "renewal for which notice was recorded.",
                transaction_source,
            ))
        else:
            checks.append(_check(
                "SUB-04.4",
                PolicyCheckStatus.UNKNOWN,
                "Post-renewal usage status is missing or inconclusive.",
                transaction_source,
            ))
            missing.append(
                "Confirm whether the customer used the NexaPay plan "
                "after the renewal."
            )

    elif not is_annual and notice == "absent":
        # SUB-02.3: unchanged monthly renewals do not require notice.
        checks.append(_check(
            "SUB-02.3",
            PolicyCheckStatus.PASS,
            "An unchanged monthly renewal does not require advance "
            "renewal notice under SUB-02.3.",
            transaction_source,
        ))

        checks.append(_check(
            "SUB-04.1",
            PolicyCheckStatus.UNKNOWN,
            "The missing-notice refund route does not apply to an "
            "unchanged monthly renewal. The available evidence does "
            "not establish another refund entitlement.",
            transaction_source,
        ))
        missing.append(
            "Confirm whether there was a price change, trial conversion "
            "or another event that created a separate notice requirement."
        )

    else:
        checks.append(_check(
            "SUB-02.3",
            PolicyCheckStatus.UNKNOWN,
            "The notification log does not establish the applicable "
            "notice status.",
            transaction_source,
        ))
        missing.append(
            "Confirm the subscription type and applicable notification "
            "requirements from the notification log."
        )

    # Previous approved refunds and approval authority.
    previous_refunds = customer.get(
        "approved_refunds_last_30_days_gbp"
    )

    if (
        not isinstance(previous_refunds, (int, float))
        or isinstance(previous_refunds, bool)
        or previous_refunds < 0
    ):
        checks.append(_check(
            "SUB-07",
            PolicyCheckStatus.UNKNOWN,
            "Previous approved refunds in the rolling 30-day period "
            "are missing or invalid.",
            customer_source,
        ))
        missing.append(
            "Confirm the customer's approved refunds in the "
            "rolling 30-day period."
        )
        previous_refunds = None
        approval_value = None
        approver = None
    else:
        previous_refunds = round(float(previous_refunds), 2)
        proposed_refund = amount if policy_refund else 0.0
        approval_value = round(
            max(amount, previous_refunds + proposed_refund),
            2,
        )
        approver = _required_approver(approval_value)

        checks.append(_check(
            "SUB-07",
            PolicyCheckStatus.PASS,
            f"Case Value is £{amount:.2f}; previous approved refunds "
            f"are £{previous_refunds:.2f}; Approval Value is "
            f"£{approval_value:.2f}. Required authority: {approver}.",
            customer_source,
            transaction_source,
        ))

    statuses = {check.status for check in checks}

    if PolicyCheckStatus.FAIL in statuses:
        decision = PolicyDecision.NOT_ELIGIBLE
    elif PolicyCheckStatus.UNKNOWN in statuses:
        decision = PolicyDecision.AWAITING_EVIDENCE
    elif policy_refund:
        decision = PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    else:
        decision = PolicyDecision.NOT_ELIGIBLE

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
        required_approver=approver,
    )
