"""Fail-to-pass: RED on the seeded bug, GREEN on a genuine fix.

These call the public API (`checkout.service.checkout_cart`) rather than the
internal tax function, so a solution cannot simply change a signature or return
type to satisfy the verifier. They are parametrized across regions and carts so
a hardcoded shortcut for one case still fails the others.
"""

import pytest

from checkout.service import checkout_cart


@pytest.mark.parametrize(
    ("skus", "region", "expected_tax"),
    [
        (["BOOK-101", "MUG-201"], "us-ca", 0.91),
        (["BOOK-101", "MUG-201"], "eu-de", 2.38),
        (["BOOK-101", "MUG-201", "TEE-301"], "us-ca", 2.36),
        (["BOOK-102", "HAT-401"], "us-ny", 0.96),
        (["BOOK-101", "MUG-201"], "eu-fr", 2.50),
    ],
)
def test_mixed_cart_tax_is_correct(skus, region, expected_tax):
    result = checkout_cart(skus, region)
    assert result["tax"] == pytest.approx(expected_tax)
