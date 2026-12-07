# Reference solution

This directory holds the **maintainer-accepted fix** for the seeded bug. It is
for grading and documentation only — the task an agent receives is the buggy
code under `tasks/checkout-sales-tax/src/`.

The fix is a one-line change in `compute_cart_tax`: the taxable subtotal must
sum **only taxable line items**, not the whole cart.

```python
# seeded bug
subtotal = sum(i.price for i in items)

# reference fix
subtotal = sum(i.price for i in taxable_items)
```

Applying it turns the full verifier green:

```bash
cp solution/checkout/tax.py tasks/checkout-sales-tax/src/checkout/tax.py
python verifier/run.py   # -> VERDICT: SOLVED
```
