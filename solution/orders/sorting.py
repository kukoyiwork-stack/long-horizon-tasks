"""Order-sorting utilities (reference solution).

This is the maintainer-accepted fix: `total` is compared numerically.
"""

from orders.models import Order


def sort_by_id(orders: list[Order]) -> list[Order]:
    return sorted(orders, key=lambda o: o.id)


def sort_by_total(orders: list[Order]) -> list[Order]:
    return sorted(orders, key=lambda o: o.total)  # FIXED: numeric
