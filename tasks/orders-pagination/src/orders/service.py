"""Public order-listing API."""

from orders.models import ORDERS, Order
from orders.sorting import sort_by_id, sort_by_total


def list_orders(sort_by: str = "id") -> list[Order]:
    """Return all orders sorted by the given field (ascending)."""
    if sort_by == "id":
        return sort_by_id(ORDERS)
    if sort_by == "total":
        return sort_by_total(ORDERS)
    raise ValueError(f"unknown sort field: {sort_by}")
