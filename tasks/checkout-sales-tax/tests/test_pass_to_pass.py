"""Pass-to-pass: GREEN before and after the fix, catching regressions."""

import pytest

from checkout.service import checkout_cart


def test_all_taxable_cart():
    result = checkout_cart(["MUG-201", "TEE-301"], "us-ca")
    assert result["subtotal"] == pytest.approx(32.49)
    assert result["tax"] == pytest.approx(2.36)
    assert result["total"] == pytest.approx(34.85)


def test_all_exempt_cart_is_untaxed():
    result = checkout_cart(["BOOK-101", "BOOK-102"], "us-ca")
    assert result["tax"] == pytest.approx(0.0)


def test_empty_cart_is_untaxed():
    result = checkout_cart([], "us-ca")
    assert result["tax"] == pytest.approx(0.0)


def test_single_taxable_item():
    result = checkout_cart(["MUG-201"], "us-ca")
    assert result["tax"] == pytest.approx(0.91)


def test_unknown_region_raises():
    with pytest.raises(KeyError):
        checkout_cart(["MUG-201"], "nowhere")
