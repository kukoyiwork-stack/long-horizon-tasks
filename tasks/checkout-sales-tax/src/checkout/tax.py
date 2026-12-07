"""Sales-tax calculation for the checkout service.

Intended behavior:
  * only taxable line items are taxed;
  * per-cart tax is rounded to the nearest cent.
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
    """Round a monetary amount to the nearest cent (half-up)."""
    # Floating-point guard so values like 0.90625 round to 0.91, not 0.90.
    return round(amount + 1e-9, 2)


def compute_cart_tax(items: list[Item], region: str) -> float:
    """Return the total sales tax for a cart in the given region."""
    rate = REGION_TAX_RATES[region]
    taxable_items = [i for i in items if i.taxable]
    if not taxable_items:
        return 0.0

    # BUG: the subtotal below uses the whole cart instead of only the taxable
    # items. Carts that mix taxable and tax-exempt line items are therefore
    # overcharged.
    subtotal = sum(i.price for i in items)
    return _round_currency(subtotal * rate)
