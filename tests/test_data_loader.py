
from src.data_loader import (
    load_customers,
    load_transactions,
    load_historical_cases,
    load_merchant_orders,
    load_support_tickets,
    load_all_data,
)


def test_load_customers():
    customers = load_customers()

    assert len(customers) > 0
    print(f"Loaded {len(customers)} customers")


def test_load_transactions():
    transactions = load_transactions()

    assert len(transactions) > 0
    print(f"Loaded {len(transactions)} transactions")


def test_load_historical_cases():
    cases = load_historical_cases()

    assert len(cases) > 0
    print(f"Loaded {len(cases)} historical cases")


def test_load_merchant_orders():
    orders = load_merchant_orders()

    assert len(orders) > 0
    assert orders[0]["evidence_id"] == "MER-EVD-4001"


def test_load_support_tickets():
    tickets = load_support_tickets()

    assert len(tickets) > 0
    print(f"Loaded {len(tickets)} support tickets")


def test_load_all_data():
    data = load_all_data()

    assert "customers" in data
    assert "transactions" in data
    assert "historical_cases" in data
    assert "merchant_orders" in data
    assert "support_tickets" in data
