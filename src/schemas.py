from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Priority(str, Enum):
    P1 = "P1"
    P2 = "P2"
    P3 = "P3"
    P4 = "P4"


class InvestigationStatus(str, Enum):
    RESOLVED = "resolved"
    NEEDS_REVIEW = "needs_review"
    ESCALATED = "escalated"
    AWAITING_EVIDENCE = "awaiting_evidence"


class SupportTicket(BaseModel):
    ticket_id: str
    customer_id: str
    issue_description: str
    priority: Optional[Priority] = None


class EvidenceItem(BaseModel):
    source: str
    description: str
    policy_reference: Optional[str] = None


class InvestigationResult(BaseModel):
    ticket_id: str
    issue_category: str
    status: InvestigationStatus
    priority: Priority
    summary: str
    recommendation: str
    evidence: list[EvidenceItem] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    requires_human_approval: bool = True
