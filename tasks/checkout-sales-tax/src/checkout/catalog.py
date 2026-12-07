"""Product catalog with taxability metadata."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    sku: str
    name: str
    price: float
    taxable: bool


CATALOG: dict[str, Item] = {
    "BOOK-101": Item("BOOK-101", "Python Cookbook", 39.99, False),
    "BOOK-102": Item("BOOK-102", "Designing Data-Intensive Apps", 45.00, False),
    "MUG-201": Item("MUG-201", "Ceramic Mug", 12.50, True),
    "TEE-301": Item("TEE-301", "Cotton T-Shirt", 19.99, True),
    "HAT-401": Item("HAT-401", "Baseball Cap", 24.00, True),
}


def lookup(sku: str) -> Item:
    if sku not in CATALOG:
        raise KeyError(f"unknown sku: {sku}")
    return CATALOG[sku]
