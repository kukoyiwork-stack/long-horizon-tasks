"""Sales-tax calculation (reference solution).

This is the maintainer-accepted fix: only taxable line items are included in
the subtotal. Compare against `tasks/checkout-sales-tax/src/checkout/tax.py`,
which contains the seeded bug.
"""

from checkout.catalog import Item

REGION_TAX_RATES: dict[str, float] = {
    "us-ca": 0.0725,
    "us-ny": 0.04,
    "us-tx": 0.0625,
    "us-fl": 0.06,
    "eu-de": 0.19,
    "eu-fr": 0.20,
}


def _round_currency(amount: float) -> float:
    return round(amount + 1e-9, 2)


def compute_cart_tax(items: list[Item], region: str) -> float:
    rate = REGION_TAX_RATES[region]
    taxable_items = [i for i in items if i.taxable]
    if not taxable_items:
        return 0.0
    subtotal = sum(i.price for i in taxable_items)  # FIXED: taxable only
    return _round_currency(subtotal * rate)
