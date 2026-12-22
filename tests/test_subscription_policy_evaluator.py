from copy import deepcopy

from src.data_loader import load_all_data
from src.policy_evaluator import PolicyDecision
from src.subscription_policy_evaluator import (
    evaluate_subscription_billing,
)


def _get_case(ticket_id: str):
    data = load_all_data()

    ticket = next(
        item for item in data["support_tickets"]
        if item["ticket_id"] == ticket_id
    )

    customer = next(
        item for item in data["customers"]
        if item["customer_id"] == ticket["customer_id"]
    )

    transactions = [
        item for item in data["transactions"]
        if item["customer_id"] == ticket["customer_id"]
    ]

    return ticket, customer, transactions


def test_missing_annual_notice_is_eligible_for_human_approval():
    ticket, customer, transactions = _get_case("TKT-3002")

    result = evaluate_subscription_billing(
        ticket,
        customer,
        transactions,
    )

    assert result.category == "subscription_billing"
    assert result.decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.approval_eligible is True
    assert result.refundable_transaction_ids == ["TXN-1006"]
    assert result.case_value_gbp == 89.99
    assert result.proposed_refund_amount_gbp == 89.99
    assert result.required_approver == "Senior Agent"

    assert any(
        check.rule_id == "SUB-04.3"
        and check.status.value == "pass"
        for check in result.checks
    )


def test_monthly_renewal_with_usage_is_not_eligible():
    ticket, customer, transactions = _get_case("TKT-3005")

    result = evaluate_subscription_billing(
        ticket,
        customer,
        transactions,
    )

    assert result.category == "subscription_billing"
    assert result.decision == PolicyDecision.NOT_ELIGIBLE
    assert result.approval_eligible is False
    assert result.refundable_transaction_ids == []
    assert result.proposed_refund_amount_gbp is None
    assert result.required_approver == "Support Agent"

    assert any(
        check.rule_id == "SUB-04.5"
        and check.status.value == "fail"
        for check in result.checks
    )


def test_security_hold_prevents_refund_eligibility():
    ticket, customer, transactions = _get_case("TKT-3002")
    customer = deepcopy(customer)
    customer["security_hold"] = True

    result = evaluate_subscription_billing(
        ticket,
        customer,
        transactions,
    )

    assert result.decision == PolicyDecision.ESCALATED
    assert result.refundable_transaction_ids == []


def test_unclear_annual_notification_log_requires_evidence():
    ticket, customer, transactions = _get_case("TKT-3002")
    transactions = deepcopy(transactions)

    renewal = next(
        item for item in transactions
        if item["transaction_id"] == "TXN-1006"
    )
    renewal["notification_log"] = "Notification log unavailable."

    result = evaluate_subscription_billing(
        ticket,
        customer,
        transactions,
    )

    assert result.decision == PolicyDecision.AWAITING_EVIDENCE
    assert result.refundable_transaction_ids == []
    assert result.missing_information


def test_explicit_no_notice_sent_is_treated_as_missing_notice():
    ticket, customer, transactions = _get_case("TKT-3002")
    transactions = deepcopy(transactions)

    renewal = next(
        item for item in transactions
        if item["transaction_id"] == "TXN-1006"
    )
    renewal["notification_log"] = "No notice sent."

    result = evaluate_subscription_billing(
        ticket,
        customer,
        transactions,
    )

    assert result.decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.approval_eligible is True
    assert result.refundable_transaction_ids == ["TXN-1006"]

    assert any(
        check.rule_id == "SUB-04.3"
        and check.status.value == "pass"
        for check in result.checks
    )