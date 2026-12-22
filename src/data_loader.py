import json
from pathlib import Path
from typing import Any

DATA_DIR = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "synthetic"
)


def load_json_file(filename: str) -> Any:
    """Load a JSON file from the synthetic data directory."""
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Could not find data file: {file_path}"
        )

    with file_path.open("r", encoding="utf-8-sig") as file:
        return json.load(file)


def load_customers() -> Any:
    return load_json_file("customers.json")


def load_transactions() -> Any:
    return load_json_file("transactions.json")


def load_historical_cases() -> Any:
    return load_json_file("historical_cases.json")


def load_support_tickets() -> Any:
    return load_json_file("support_tickets.json")


def load_merchant_orders() -> Any:
    return load_json_file("merchant_orders.json")


def load_all_data() -> dict[str, Any]:
    """Load all operational datasets into one dictionary."""
    return {
        "customers": load_customers(),
        "transactions": load_transactions(),
        "historical_cases": load_historical_cases(),
        "support_tickets": load_support_tickets(),
        "merchant_orders": load_merchant_orders(),
    }