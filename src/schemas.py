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


class PolicyCheckStatus(str, Enum):
    PASS = "pass"
    FAIL = "fail"
    UNKNOWN = "unknown"
    NOT_APPLICABLE = "not_applicable"


class PolicyDecision(str, Enum):
    ELIGIBLE_FOR_HUMAN_APPROVAL = "eligible_for_human_approval"
    NOT_ELIGIBLE = "not_eligible"
    AWAITING_EVIDENCE = "awaiting_evidence"
    ESCALATED = "escalated"
    NOT_APPLICABLE = "not_applicable"


class SupportTicket(BaseModel):
    ticket_id: str
    customer_id: str
    issue_description: str
    priority: Optional[Priority] = None


class EvidenceItem(BaseModel):
    source: str
    description: str
    policy_reference: Optional[str] = None


class PolicyCheck(BaseModel):
    rule_id: str
    status: PolicyCheckStatus
    details: str
    evidence_sources: list[str] = Field(default_factory=list)


class PolicyEvaluation(BaseModel):
    category: str
    decision: PolicyDecision
    approval_eligible: Optional[bool] = None

    duplicate_transaction_ids: list[str] = Field(default_factory=list)
    refundable_transaction_ids: list[str] = Field(default_factory=list)

    case_value_gbp: Optional[float] = None
    proposed_refund_amount_gbp: Optional[float] = None
    previous_approved_refunds_gbp: Optional[float] = None
    approval_value_gbp: Optional[float] = None
    required_approver: Optional[str] = None

    checks: list[PolicyCheck] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)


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
    policy_evaluation: Optional[PolicyEvaluation] = None