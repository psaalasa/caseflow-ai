
import json

import pytest

import src.investigation_engine as engine
from src.schemas import InvestigationStatus, PolicyDecision


@pytest.fixture
def sample_data():
    return {
        "support_tickets": [
            {
                "ticket_id": "TKT-3001",
                "customer_id": "NXP-C002",
                "complaint_text": "I was charged twice for the same order.",
                "suspected_category": "DSP-DUP / REF",
                "priority": "P3",
                "status": "Open",
                "submission_date": "2026-12-13T09:15:00Z",
            },
            {
                "ticket_id": "TKT-3002",
                "customer_id": "NXP-C001",
                "complaint_text": "I have a billing enquiry.",
                "suspected_category": "SUB",
                "priority": "P4",
                "status": "Open",
                "submission_date": "2026-12-13T09:15:00Z",
            },
        ],
        "customers": [
            {
                "customer_id": "NXP-C002",
                "full_name": "Test Customer",
                "account_status": "Active",
                "verification_level": "Level 1 passed",
                "security_indicators": [],
                "security_hold": False,
                "approved_refunds_last_30_days_gbp": 0.0,
            },
            {
                "customer_id": "NXP-C001",
                "full_name": "Another Customer",
                "account_status": "Active",
                "verification_level": "Level 1 passed",
                "security_indicators": [],
                "security_hold": False,
                "approved_refunds_last_30_days_gbp": 0.0,
            },
        ],
        "transactions": [
            {
                "transaction_id": "TXN-1001",
                "customer_id": "NXP-C002",
                "amount_gbp": 24.99,
                "currency": "GBP",
                "transaction_date": "2026-12-04T10:02:00Z",
                "transaction_type": "Card purchase",
                "transaction_status": "Completed",
                "merchant": "Northstar Home Supplies",
                "payment_method_id": "PM-C002-01",
                "checkout_session_id": "CHK-2002",
                "debit_entry": True,
                "reversal_entry": False,
                "dispute_hold": False,
                "refund_or_chargeback_status": None,
                "merchant_order_reference": "ORD-7781",
            },
            {
                "transaction_id": "TXN-1002",
                "customer_id": "NXP-C002",
                "amount_gbp": 24.99,
                "currency": "GBP",
                "transaction_date": "2026-12-04T10:08:00Z",
                "transaction_type": "Card purchase",
                "transaction_status": "Completed",
                "merchant": "Northstar Home Supplies",
                "payment_method_id": "PM-C002-01",
                "checkout_session_id": "CHK-2002",
                "debit_entry": True,
                "reversal_entry": False,
                "dispute_hold": False,
                "refund_or_chargeback_status": None,
                "merchant_order_reference": "ORD-7781",
            },
            {
                "transaction_id": "TXN-1003",
                "customer_id": "NXP-C001",
                "amount_gbp": 14.99,
                "currency": "GBP",
                "transaction_status": "Completed",
                "merchant": "Other Merchant",
                "debit_entry": True,
            },
        ],
        "merchant_orders": [
            {
                "evidence_id": "MER-EVD-TEST-001",
                "merchant_response_id": "MRR-TEST-001",
                "customer_id": "NXP-C002",
                "merchant": "Northstar Home Supplies",
                "merchant_order_reference": "ORD-7781",
                "linked_transaction_ids": ["TXN-1001", "TXN-1002"],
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
                "verification_method": "Test merchant verification",
            }
        ],
        "historical_cases": [
            {
                "case_id": "HIS-2001",
                "customer_id": "NXP-C002",
                "case_type": "Duplicate charge",
                "resolution": "Refund issued",
            },
            {
                "case_id": "HIS-2002",
                "customer_id": "NXP-C001",
                "case_type": "Subscription enquiry",
                "resolution": "Information provided",
            },
        ],
    }


@pytest.fixture
def sample_policy():
    return [
        {
            "chunk_id": "chunk-001",
            "content": (
                "A duplicate charge investigation requires "
                "comparison of transaction and order evidence."
            ),
            "metadata": {
                "section_id": "DSP-04.1",
                "section_title": "Duplicate Charge Investigation",
            },
            "distance": 0.15,
        }
    ]


@pytest.fixture
def valid_llm_response():
    return {
        "ticket_id": "TKT-3001",
        "issue_category": "Duplicate charge",
        "status": "needs_review",
        "priority": "P3",
        "summary": (
            "Two completed transactions of the same amount "
            "are associated with the customer."
        ),
        "recommendation": (
            "Review the transaction and order evidence "
            "before deciding whether a refund is appropriate."
        ),
        "evidence": [
            {
                "source": "Ticket TKT-3001",
                "description": "Customer reports two charges.",
                "policy_reference": None,
            },
            {
                "source": "Transaction TXN-1001",
                "description": "First completed transaction.",
                "policy_reference": None,
            },
            {
                "source": "Policy section DSP-04.1",
                "description": "Relevant duplicate charge policy.",
                "policy_reference": "DSP-04.1",
            },
        ],
        "missing_information": [],
        "requires_human_approval": False,
    }


def configure_dependencies(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    """Configure mocked external dependencies."""

    monkeypatch.setattr(
        engine,
        "load_all_data",
        lambda: sample_data,
    )

    monkeypatch.setattr(
        engine,
        "search_policy",
        lambda query, n_results: sample_policy,
    )

    monkeypatch.setattr(
        engine,
        "generate_response",
        lambda **kwargs: json.dumps(valid_llm_response),
    )


def test_investigate_ticket_returns_valid_result(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    result = engine.investigate_ticket("TKT-3001")

    assert result.ticket_id == "TKT-3001"
    assert result.issue_category == "Duplicate charge"
    assert result.status == InvestigationStatus.NEEDS_REVIEW
    assert len(result.evidence) == 3


def test_successful_duplicate_evaluation_is_attached(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    result = engine.investigate_ticket("TKT-3001")

    evaluation = result.policy_evaluation

    assert evaluation is not None
    assert evaluation.decision == PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL
    assert evaluation.approval_eligible is True

    assert evaluation.duplicate_transaction_ids == [
        "TXN-1001",
        "TXN-1002",
    ]

    assert evaluation.refundable_transaction_ids == [
        "TXN-1002",
    ]

    assert evaluation.case_value_gbp == 49.98
    assert evaluation.proposed_refund_amount_gbp == 24.99
    assert evaluation.previous_approved_refunds_gbp == 0.0
    assert evaluation.approval_value_gbp == 49.98
    assert evaluation.required_approver == "Support Agent"

    assert result.missing_information == []


def test_merchant_order_evidence_is_investigation_context(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    captured_prompts = []

    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    def capture_response(**kwargs):
        captured_prompts.append(kwargs["user_prompt"])
        return json.dumps(valid_llm_response)

    monkeypatch.setattr(
        engine,
        "generate_response",
        capture_response,
    )

    engine.investigate_ticket("TKT-3001")

    prompt = captured_prompts[0]

    assert "MER-EVD-TEST-001" in prompt
    assert "MRR-TEST-001" in prompt
    assert "ORD-7781" in prompt


def test_investigation_always_requires_human_approval(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    result = engine.investigate_ticket("TKT-3001")

    assert result.requires_human_approval is True


def test_llm_cannot_override_deterministic_policy_status(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    misleading_response = valid_llm_response.copy()
    misleading_response["status"] = "resolved"
    misleading_response["recommendation"] = "Refund has been issued."

    monkeypatch.setattr(
        engine,
        "generate_response",
        lambda **kwargs: json.dumps(misleading_response),
    )

    result = engine.investigate_ticket("TKT-3001")

    assert result.status == InvestigationStatus.NEEDS_REVIEW
    assert result.requires_human_approval is True
    assert "No refund has been issued" in result.recommendation


def test_missing_single_order_evidence_requires_more_evidence(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    sample_data["merchant_orders"] = []

    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    result = engine.investigate_ticket("TKT-3001")

    assert result.status == InvestigationStatus.AWAITING_EVIDENCE
    assert result.policy_evaluation.approval_eligible is False
    assert result.policy_evaluation.refundable_transaction_ids == []

    assert any(
        check.rule_id == "RFD-04.1-condition-4"
        and check.status.value == "unknown"
        for check in result.policy_evaluation.checks
    )


def test_only_customer_transactions_are_included(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    captured_prompts = []

    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    def capture_response(**kwargs):
        captured_prompts.append(kwargs["user_prompt"])
        return json.dumps(valid_llm_response)

    monkeypatch.setattr(
        engine,
        "generate_response",
        capture_response,
    )

    engine.investigate_ticket("TKT-3001")

    prompt = captured_prompts[0]

    assert "TXN-1001" in prompt
    assert "TXN-1002" in prompt
    assert "TXN-1003" not in prompt


def test_only_customer_historical_cases_are_included(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    captured_prompts = []

    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    def capture_response(**kwargs):
        captured_prompts.append(kwargs["user_prompt"])
        return json.dumps(valid_llm_response)

    monkeypatch.setattr(
        engine,
        "generate_response",
        capture_response,
    )

    engine.investigate_ticket("TKT-3001")

    prompt = captured_prompts[0]

    assert "HIS-2001" in prompt
    assert "HIS-2002" not in prompt


def test_investigation_rejects_unknown_evidence_source(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    invalid_response = valid_llm_response.copy()
    invalid_response["evidence"] = [
        {
            "source": "Invented transaction TXN-9999",
            "description": "An unsupported transaction.",
            "policy_reference": None,
        }
    ]

    monkeypatch.setattr(
        engine,
        "generate_response",
        lambda **kwargs: json.dumps(invalid_response),
    )

    with pytest.raises(engine.InvestigationOutputError):
        engine.investigate_ticket("TKT-3001")


def test_investigation_rejects_unknown_policy_reference(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        valid_llm_response,
    )

    invalid_response = valid_llm_response.copy()
    invalid_response["evidence"] = [
        {
            "source": "Policy section DSP-04.1",
            "description": "Policy evidence.",
            "policy_reference": "FAKE-99.9",
        }
    ]

    monkeypatch.setattr(
        engine,
        "generate_response",
        lambda **kwargs: json.dumps(invalid_response),
    )

    with pytest.raises(engine.InvestigationOutputError):
        engine.investigate_ticket("TKT-3001")


def test_investigation_rejects_invalid_json(
    monkeypatch,
    sample_data,
    sample_policy,
):
    monkeypatch.setattr(
        engine,
        "load_all_data",
        lambda: sample_data,
    )

    monkeypatch.setattr(
        engine,
        "search_policy",
        lambda query, n_results: sample_policy,
    )

    monkeypatch.setattr(
        engine,
        "generate_response",
        lambda **kwargs: "This is not JSON.",
    )

    with pytest.raises(engine.InvestigationOutputError):
        engine.investigate_ticket("TKT-3001")


def test_investigation_rejects_unknown_ticket(
    monkeypatch,
    sample_data,
):
    monkeypatch.setattr(
        engine,
        "load_all_data",
        lambda: sample_data,
    )

    with pytest.raises(engine.InvestigationDataError):
        engine.investigate_ticket("TKT-9999")


def test_investigation_rejects_missing_customer(
    monkeypatch,
    sample_data,
):
    sample_data["support_tickets"][0]["customer_id"] = "NXP-MISSING"

    monkeypatch.setattr(
        engine,
        "load_all_data",
        lambda: sample_data,
    )

    with pytest.raises(engine.InvestigationDataError):
        engine.investigate_ticket("TKT-3001")


def test_investigation_rejects_empty_ticket_id():
    with pytest.raises(ValueError):
        engine.investigate_ticket("")


def test_investigation_rejects_invalid_policy_limit():
    with pytest.raises(ValueError):
        engine.investigate_ticket(
            "TKT-3001",
            policy_results_limit=0,
        )


def test_duplicate_investigation_excludes_unrelated_goodwill_policy():
    references = {
        "RFD-04.1",
        "RFD-04.2",
        "RFD-09.1",
        "RFD-09.4",
        "DSP-03.1",
        "DSP-03.2",
        "DSP-03.3",
        "DSP-04.4",
    }

    result = engine._filter_relevant_policy_references(
        category="duplicate_charge",
        references=references,
    )

    assert "RFD-04.1" in result
    assert "RFD-09.1" in result
    assert "DSP-03.1" in result
    assert "DSP-03.2" in result
    assert "DSP-03.3" in result
    assert "DSP-04.4" in result
    assert "RFD-09.4" not in result


def test_not_applicable_policy_evaluation_is_attached(
    monkeypatch,
    sample_data,
    sample_policy,
    valid_llm_response,
):
    # Create an unrelated billing enquiry, not a subscription complaint.
    unrelated_ticket = sample_data["support_tickets"][1]
    unrelated_ticket["suspected_category"] = "GENERAL"
    unrelated_ticket["complaint_text"] = "I have a general billing enquiry."

    non_duplicate_response = valid_llm_response.copy()
    non_duplicate_response["ticket_id"] = "TKT-3002"
    non_duplicate_response["issue_category"] = "General billing"
    non_duplicate_response["evidence"] = [
        {
            "source": "Ticket TKT-3002",
            "description": "Customer reports a general billing enquiry.",
            "policy_reference": None,
        }
    ]

    configure_dependencies(
        monkeypatch,
        sample_data,
        sample_policy,
        non_duplicate_response,
    )

    result = engine.investigate_ticket("TKT-3002")

    assert result.policy_evaluation is not None
    assert result.policy_evaluation.decision == PolicyDecision.NOT_APPLICABLE
    assert result.requires_human_approval is True


def test_subscription_investigation_retrieves_decisive_policy_sections(
    monkeypatch,
):
    from src.schemas import (
        PolicyCheck,
        PolicyCheckStatus,
        PolicyEvaluation,
    )

    retrieved_sections = []

    def fake_get_policy_section(section_id):
        retrieved_sections.append(section_id)

        return {
            "chunk_id": f"chunk-{section_id}",
            "content": f"Full policy content for {section_id}",
            "metadata": {"section_id": section_id},
            "distance": None,
        }

    monkeypatch.setattr(
        engine,
        "get_policy_section",
        fake_get_policy_section,
    )

    evaluation = PolicyEvaluation(
        category="subscription_billing",
        decision=PolicyDecision.ELIGIBLE_FOR_HUMAN_APPROVAL,
        checks=[
            PolicyCheck(
                rule_id="SUB-04.3",
                status="pass",
                details="Required renewal notice was not sent.",
            )
        ],
    )

    policies = engine._retrieve_decisive_policy_sections(
        evaluation,
        [],
    )

    assert set(retrieved_sections) == {
        "SUB-02.3",
        "SUB-04.3",
    }

    retrieved_ids = {
        policy["metadata"]["section_id"]
        for policy in policies
    }

    assert retrieved_ids == {
        "SUB-02.3",
        "SUB-04.3",
    }


def test_investigation_rejects_mismatched_policy_source_and_reference(
    valid_llm_response,
):
    invalid_response = json.loads(json.dumps(valid_llm_response))

    policy_evidence = next(
        item
        for item in invalid_response["evidence"]
        if item["source"].startswith("Policy section ")
    )

    policy_evidence["policy_reference"] = "RFD-04.1"

    with pytest.raises(
        engine.InvestigationOutputError,
        match="Policy evidence source and policy reference do not match",
    ):
        engine._validate_investigation(
            raw_response=json.dumps(invalid_response),
            ticket_id="TKT-3001",
            allowed_sources={
                "Ticket TKT-3001",
                "Transaction TXN-1001",
                "Policy section DSP-04.1",
            },
            allowed_policy_references={
                "DSP-04.1",
                "RFD-04.1",
            },
        )
