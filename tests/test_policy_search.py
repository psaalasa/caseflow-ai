
import pytest

from src.policy_search import search_policy


def test_search_returns_relevant_duplicate_charge_policy():
    results = search_policy(
        "What four conditions define a confirmed Duplicate Charge?",
        n_results=5,
    )

    assert len(results) > 0

    section_ids = [
        result["metadata"]["section_id"]
        for result in results
    ]

    assert "RFD-04.1" in section_ids


def test_search_returns_policy_content():
    results = search_policy(
        "What are the conditions for refunding a duplicate charge?"
    )

    assert results

    for result in results:
        assert result["content"]
        assert "section_id" in result["metadata"]
        assert "distance" in result


def test_search_rejects_empty_query():
    with pytest.raises(ValueError):
        search_policy("")


def test_search_rejects_invalid_result_count():
    with pytest.raises(ValueError):
        search_policy("duplicate charge", n_results=0)
