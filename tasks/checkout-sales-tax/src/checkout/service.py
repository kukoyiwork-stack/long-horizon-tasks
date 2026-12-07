"""Public checkout API used by the application layer."""

from checkout.catalog import lookup
from checkout.tax import compute_cart_tax


def checkout_cart(skus: list[str], region: str) -> dict:
    """Compute the subtotal, tax and total for a cart of SKUs."""
    items = [lookup(sku) for sku in skus]
    subtotal = sum(i.price for i in items)
    tax = compute_cart_tax(items, region)
    return {
        "subtotal": round(subtotal, 2),
        "tax": tax,
        "total": round(subtotal + tax, 2),
    }
