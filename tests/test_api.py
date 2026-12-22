from fastapi.testclient import TestClient

import app as api
from src.investigation_engine import (
    InvestigationDataError,
    InvestigationEngineError,
)


client = TestClient(api.app)


def _sample_investigation():
    return {
        "ticket_id": "TKT-3002",
        "issue_category": "subscription_billing",
        "status": "needs_review",
        "priority": "P3",
        "summary": "Annual renewal notice was not recorded.",
        "recommendation": "Review the eligible refund with an authorised agent.",
        "evidence": [],
        "missing_information": [],
        "requires_human_approval": True,
        "policy_evaluation": None,
    }


def test_health_endpoint_returns_healthy_status():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "Caseflow AI",
    }


def test_investigation_endpoint_returns_valid_result(monkeypatch):
    monkeypatch.setattr(
        api,
        "investigate_ticket",
        lambda ticket_id: _sample_investigation(),
    )

    response = client.post("/investigate/TKT-3002")

    assert response.status_code == 200
    assert response.json()["ticket_id"] == "TKT-3002"
    assert response.json()["issue_category"] == "subscription_billing"
    assert response.json()["requires_human_approval"] is True


def test_investigation_data_error_returns_404(monkeypatch):
    def raise_data_error(ticket_id):
        raise InvestigationDataError("Ticket not found.")

    monkeypatch.setattr(api, "investigate_ticket", raise_data_error)

    response = client.post("/investigate/TKT-9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Ticket not found."


def test_investigation_engine_error_returns_502(monkeypatch):
    def raise_engine_error(ticket_id):
        raise InvestigationEngineError("Investigation generation failed.")

    monkeypatch.setattr(api, "investigate_ticket", raise_engine_error)

    response = client.post("/investigate/TKT-3002")

    assert response.status_code == 502
    assert response.json()["detail"] == "Investigation generation failed."


def test_value_error_returns_400(monkeypatch):
    def raise_value_error(ticket_id):
        raise ValueError("Invalid investigation request.")

    monkeypatch.setattr(api, "investigate_ticket", raise_value_error)

    response = client.post("/investigate/TKT-3002")

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid investigation request."


def test_unexpected_error_returns_generic_500(monkeypatch):
    def raise_unexpected_error(ticket_id):
        raise RuntimeError("Internal implementation detail.")

    monkeypatch.setattr(api, "investigate_ticket", raise_unexpected_error)

    response = client.post("/investigate/TKT-3002")

    assert response.status_code == 500
    assert response.json()["detail"] == (
        "An unexpected investigation error occurred."
    )
    assert "Internal implementation detail" not in response.text
