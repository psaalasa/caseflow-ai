
import json
from pathlib import Path
from statistics import mean

from src.policy_search import search_policy


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "synthetic"
EVALUATION_DIR = PROJECT_ROOT / "evaluation"


def load_json(file_path: Path):
    """Load a JSON file."""

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def evaluate_ticket(
    ticket: dict,
    ground_truth: dict,
    k: int = 10,
) -> dict:
    """Evaluate initial policy retrieval for one support ticket."""

    query = ticket["complaint_text"]

    expected_references = set(
        ground_truth["initial_references"]
    )

    results = search_policy(
        query,
        n_results=k,
    )

    matched_at_5 = set()
    matched_at_10 = set()
    first_relevant_rank = None

    for rank, result in enumerate(results, start=1):

        # Only count the exact section retrieved.
        # A parent policy reference does not automatically
        # count as a match for one of its subsections.
        section_id = result["metadata"].get("section_id")

        if section_id not in expected_references:
            continue

        if rank <= 5:
            matched_at_5.add(section_id)

        matched_at_10.add(section_id)

        if first_relevant_rank is None:
            first_relevant_rank = rank

    recall_at_5 = len(matched_at_5) / len(expected_references)

    recall_at_10 = len(matched_at_10) / len(expected_references)

    reciprocal_rank = (
        1 / first_relevant_rank
        if first_relevant_rank is not None
        else 0
    )

    return {
        "ticket_id": ticket["ticket_id"],
        "expected_count": len(expected_references),
        "recall_at_5": recall_at_5,
        "recall_at_10": recall_at_10,
        "reciprocal_rank": reciprocal_rank,
        "first_relevant_rank": first_relevant_rank,
        "matched_at_10": sorted(matched_at_10),
        "missing_at_10": sorted(
            expected_references - matched_at_10
        ),
        "retrieved": [
            {
                "rank": rank,
                "section_id": result["metadata"]["section_id"],
                "title": result["metadata"]["section_title"],
                "distance": result["distance"],
            }
            for rank, result in enumerate(results, start=1)
        ],
    }


def main():
    """Evaluate initial policy retrieval across all eight tickets."""

    tickets = load_json(
        DATA_DIR / "support_tickets.json"
    )

    ground_truth_cases = load_json(
        EVALUATION_DIR / "retrieval_ground_truth.json"
    )

    tickets_by_id = {
        ticket["ticket_id"]: ticket
        for ticket in tickets
    }

    results = []

    print("\nNexaPay Initial Policy Retrieval Evaluation")
    print("=" * 55)

    for ground_truth in ground_truth_cases:
        ticket_id = ground_truth["ticket_id"]

        if ticket_id not in tickets_by_id:
            raise ValueError(
                f"No support ticket found for {ticket_id}"
            )

        result = evaluate_ticket(
            tickets_by_id[ticket_id],
            ground_truth,
        )

        results.append(result)

        print(f"\nTicket: {result['ticket_id']}")

        print(
            f"Expected initial policies: "
            f"{result['expected_count']}"
        )

        print(
            f"Recall@5:  {result['recall_at_5']:.2%}"
        )

        print(
            f"Recall@10: {result['recall_at_10']:.2%}"
        )

        print(
            f"First relevant result: "
            f"{result['first_relevant_rank']}"
        )

        print(
            f"MRR contribution: "
            f"{result['reciprocal_rank']:.4f}"
        )

        print("Retrieved policies:")

        for item in result["retrieved"]:
            print(
                f"  {item['rank']}. "
                f"{item['section_id']} - "
                f"{item['title']} "
                f"(distance: {item['distance']:.4f})"
            )

        print(
            "Missing expected references at 10:",
            ", ".join(result["missing_at_10"]) or "None",
        )

    print("\n" + "=" * 55)
    print("OVERALL INITIAL RETRIEVAL RESULTS")
    print("=" * 55)

    print(
        f"Mean Recall@5:  "
        f"{mean(r['recall_at_5'] for r in results):.2%}"
    )

    print(
        f"Mean Recall@10: "
        f"{mean(r['recall_at_10'] for r in results):.2%}"
    )

    print(
        f"Mean Reciprocal Rank: "
        f"{mean(r['reciprocal_rank'] for r in results):.4f}"
    )

    print(f"Tickets evaluated: {len(results)}")


if __name__ == "__main__":
    main()
