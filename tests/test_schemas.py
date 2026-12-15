
import pytest
from pydantic import ValidationError

from src.schemas import (
    Priority,
    InvestigationStatus,
    SupportTicket,
    InvestigationResult,
)


def test_valid_support_ticket():
    ticket = SupportTicket(
        ticket_id="TKT-3001",
        customer_id="C002",
        issue_description="I was charged twice for the same purchase.",
    )

    assert ticket.ticket_id == "TKT-3001"
    assert ticket.customer_id == "C002"


def test_valid_investigation_result():
    result = InvestigationResult(
        ticket_id="TKT-3001",
        issue_category="duplicate_charge",
        status=InvestigationStatus.NEEDS_REVIEW,
        priority=Priority.P3,
        summary="Two completed charges were identified.",
        recommendation="Review the second charge for a potential refund.",
    )

    assert result.priority == Priority.P3
    assert result.status == InvestigationStatus.NEEDS_REVIEW
    assert result.requires_human_approval is True


def test_invalid_priority_is_rejected():
    with pytest.raises(ValidationError):
        InvestigationResult(
            ticket_id="TKT-3001",
            issue_category="duplicate_charge",
            status=InvestigationStatus.NEEDS_REVIEW,
            priority="URGENT",
            summary="Test",
            recommendation="Test",
        )
