"""Pass-to-pass: GREEN before and after the fix, catching regressions."""

import pytest

from orders.models import ORDERS
from orders.service import list_orders


def test_sort_by_id_ascending():
    assert [o.id for o in list_orders("id")] == list(range(1, len(ORDERS) + 1))


def test_default_sort_is_id():
    assert [o.id for o in list_orders()] == [o.id for o in list_orders("id")]


def test_returns_all_orders():
    assert len(list_orders("total")) == len(ORDERS)


def test_unknown_field_raises():
    with pytest.raises(ValueError):
        list_orders("bogus")
