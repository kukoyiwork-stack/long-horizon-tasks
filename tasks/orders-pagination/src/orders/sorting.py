"""Order-sorting utilities.

The bug lives in `sort_by_total`.
"""

from orders.models import Order


def sort_by_id(orders: list[Order]) -> list[Order]:
    return sorted(orders, key=lambda o: o.id)


def sort_by_total(orders: list[Order]) -> list[Order]:
    # BUG: compares totals as strings, so multi-digit totals sort
    # lexicographically (e.g. "100" < "20") instead of numerically.
    return sorted(orders, key=lambda o: str(o.total))
