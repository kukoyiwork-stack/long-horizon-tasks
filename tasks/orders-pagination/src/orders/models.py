"""Order model and seed data."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    id: int
    customer: str
    total: float


# Totals intentionally mix single- and multi-digit values so that lexicographic
# and numeric ordering diverge.
ORDERS = [
    Order(1, "customer-1", 9.0),
    Order(2, "customer-2", 100.0),
    Order(3, "customer-3", 10.0),
    Order(4, "customer-4", 3.0),
    Order(5, "customer-5", 20.0),
    Order(6, "customer-6", 5.0),
    Order(7, "customer-7", 90.0),
    Order(8, "customer-8", 1.0),
]
