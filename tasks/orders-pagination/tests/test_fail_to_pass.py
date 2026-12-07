"""Fail-to-pass: RED on the seeded bug, GREEN on a genuine fix."""

from orders.service import list_orders


def test_sort_by_total_is_numeric():
    totals = [o.total for o in list_orders("total")]
    assert totals == [1.0, 3.0, 5.0, 9.0, 10.0, 20.0, 90.0, 100.0]
