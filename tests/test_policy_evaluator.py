from copy import deepcopy
from datetime import datetime, timedelta, timezone

import pytest

from src.policy_evaluator import evaluate_duplicate_charge
from src.schemas import PolicyDecision


@pytest.fixture
def customer():
    return {
        "customer_id": "NXP-C002",
        "verification_level": "Level 1 passed",
        "security_indicators": [],
        "security_hold": False,
        "approved_refunds_last_30_days_gbp": 0.0,
    }


@pytest.fixture
def ticket():
    return {
        "ticket_id": "TKT-3001",
        "customer_id": "NXP-C002",
        "suspected_category": "Duplicate charge",
        "issue_description": "I was charged twice for the same order.",
        "submission_date": "2026-12-14T09:15:00Z",
    }


def make_transaction(
    transaction_id: str,
    minute: int,
    *,
    customer_id: str = "NXP-C002",
    merchant: str = "Northstar Home Supplies",
    amount: float = 24.99,
    payment_method_id: str = "PM-C002-01",
    checkout_session_id: str = "CHK-2002",
    order_reference: str = "ORD-7781",
    dispute_hold: bool = False,
    reversal_entry: bool = False,
    refund_status=None,
):
    transaction_time = datetime(
        2026, 12, 13, 10, minute, tzinfo=timezone.utc
    )

    return {
        "transaction_id": transaction_id,
        "customer_id": customer_id,
        "merchant": merchant,
        "amount_gbp": amount,
        "currency": "GBP",
        "transaction_date": transaction_time.isoformat(),
        "transaction_type": "Card purchase",
        "transaction_status": "Completed",
        "payment_method_id": payment_method_id,
        "checkout_session_id": checkout_session_id,
        "debit_entry": True,
        "reversal_entry": reversal_entry,
        "dispute_hold": dispute_hold,
        "refund_or_chargeback_status": refund_status,
        "merchant_order_reference": order_reference,
    }


def make_merchant_order(transaction_ids):
    return {
        "evidence_id": "MER-EVD-TEST-001",
        "merchant_response_id": "MRR-TEST-001",
        "customer_id": "NXP-C002",
        "merchant": "Northstar Home Supplies",
        "merchant_order_reference": "ORD-7781",
        "linked_transaction_ids": transaction_ids,
        "order_total": 24.99,
        "currency": "GBP",
        "items": [
            {
                "item_reference": "NSH-STORAGE-BOX-SET",
                "description": "Storage box set",
                "quantity": 1,
                "unit_price": 24.99,
            }
        ],
        "fulfilment_status": "Delivered",
        "merchant_response_status": "Received",
        "evidence_source": "Merchant order response",
        "received_at": "2026-12-13T11:30:00Z",
        "verification_status": "Verified",
        "verification_method": (
            "Merchant order reference and transaction linkage "
            "checked against NexaPay ledger records"
        ),
    }


@pytest.fixture
def duplicate_transactions():
    return [
        make_transaction("TXN-1001", 2),
        make_transaction("TXN-1002", 8),
    ]


def evaluate(ticket, customer, transactions, merchant_orders=None):
    return evaluate_duplicate_charge(
        ticket=ticket,
        customer=customer,
        transactions=transactions,
        merchant_orders=merchant_orders or [],
    )


def test_verified_duplicate_is_eligible_for_human_approval(
    ticket, customer, duplicate_transactions
):
    order = make_merchant_order(["TXN-1001", "TXN-1002"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.approval_eligible is True
    assert result.duplicate_transaction_ids == ["TXN-1001", "TXN-1002"]
    assert result.refundable_transaction_ids == ["TXN-1002"]
    assert result.proposed_refund_amount_gbp == pytest.approx(24.99)
    assert result.required_approver == "Support Agent"


def test_missing_merchant_evidence_does_not_authorise_refund(
    ticket, customer, duplicate_transactions
):
    result = evaluate(ticket, customer, duplicate_transactions)

    assert result.decision == PolicyDecision.AWAITING_EVIDENCE
    assert result.approval_eligible is not True
    assert result.refundable_transaction_ids == []
    assert result.missing_information


def test_merchant_evidence_linked_to_wrong_transactions_is_rejected(
    ticket, customer, duplicate_transactions
):
    order = make_merchant_order(["TXN-1001", "TXN-9999"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision == PolicyDecision.AWAITING_EVIDENCE
    assert result.refundable_transaction_ids == []


def test_merchant_order_with_inconsistent_total_is_rejected(
    ticket, customer, duplicate_transactions
):
    order = make_merchant_order(["TXN-1001", "TXN-1002"])
    order["order_total"] = 49.98

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision != PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.refundable_transaction_ids == []


def test_transactions_more_than_ten_minutes_apart_are_not_confirmed_duplicates(
    ticket, customer
):
    transactions = [
        make_transaction("TXN-1001", 2),
        make_transaction("TXN-1002", 15),
    ]

    result = evaluate(ticket, customer, transactions)

    assert result.decision == PolicyDecision.AWAITING_EVIDENCE
    assert result.refundable_transaction_ids == []


def test_three_linked_debits_refund_every_charge_after_the_first(
    ticket, customer
):
    transactions = [
        make_transaction("TXN-1001", 2),
        make_transaction("TXN-1002", 5),
        make_transaction("TXN-1003", 8),
    ]
    order = make_merchant_order(
        ["TXN-1001", "TXN-1002", "TXN-1003"]
    )

    result = evaluate(ticket, customer, transactions, [order])

    assert result.decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.duplicate_transaction_ids == [
        "TXN-1001",
        "TXN-1002",
        "TXN-1003",
    ]
    assert result.refundable_transaction_ids == [
        "TXN-1002",
        "TXN-1003",
    ]
    assert result.proposed_refund_amount_gbp == pytest.approx(49.98)


def test_approval_value_uses_case_value_or_rolling_refunds_whichever_is_greater(
    ticket, customer, duplicate_transactions
):
    customer["approved_refunds_last_30_days_gbp"] = 80.00
    order = make_merchant_order(["TXN-1001", "TXN-1002"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.previous_approved_refunds_gbp == pytest.approx(80.00)
    assert result.approval_value_gbp == pytest.approx(104.99)
    assert result.required_approver == "Senior Agent"


def test_security_hold_prevents_refund_eligibility(
    ticket, customer, duplicate_transactions
):
    customer["security_hold"] = True
    order = make_merchant_order(["TXN-1001", "TXN-1002"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision == PolicyDecision.ESCALATED
    assert result.approval_eligible is False
    assert result.refundable_transaction_ids == []


def test_security_indicator_prevents_refund_eligibility(
    ticket, customer, duplicate_transactions
):
    customer["security_indicators"] = ["Suspicious account activity"]
    order = make_merchant_order(["TXN-1001", "TXN-1002"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision == PolicyDecision.ESCALATED
    assert result.refundable_transaction_ids == []


def test_active_dispute_hold_does_not_allow_automatic_refund(
    ticket, customer, duplicate_transactions
):
    duplicate_transactions[1]["dispute_hold"] = True
    order = make_merchant_order(["TXN-1001", "TXN-1002"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision != PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.refundable_transaction_ids == []


def test_reversed_transaction_cannot_be_refunded(
    ticket, customer, duplicate_transactions
):
    duplicate_transactions[1]["reversal_entry"] = True
    order = make_merchant_order(["TXN-1001", "TXN-1002"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision != PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.refundable_transaction_ids == []


def test_unrelated_customer_transaction_is_not_in_duplicate_group(
    ticket, customer, duplicate_transactions
):
    duplicate_transactions[1]["customer_id"] = "NXP-C999"
    order = make_merchant_order(["TXN-1001", "TXN-1002"])

    result = evaluate(
        ticket,
        customer,
        duplicate_transactions,
        [order],
    )

    assert result.decision != PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert result.refundable_transaction_ids == []


def test_non_duplicate_ticket_is_not_applicable(
    customer, duplicate_transactions
):
    non_duplicate_ticket = {
        "ticket_id": "TKT-3002",
        "customer_id": "NXP-C002",
        "suspected_category": "Subscription billing",
        "issue_description": "I was charged for a subscription I cancelled.",
        "submission_date": "2026-12-13T09:15:00Z",
    }

    result = evaluate(
        non_duplicate_ticket,
        customer,
        duplicate_transactions,
    )

    assert result.decision == PolicyDecision.NOT_APPLICABLE
    assert result.refundable_transaction_ids == []