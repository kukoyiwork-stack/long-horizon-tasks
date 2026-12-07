# Task: fix sales tax on mixed carts

In the checkout service, carts that mix taxable and tax-exempt line items are
sometimes overcharged sales tax. Carts that are entirely taxable or entirely
tax-exempt are correct.

Find the root cause and fix it so every cart is taxed correctly. Add or update
tests to cover the mixed-cart case.

The `tests/` directory in this task contains fixtures you can use to reproduce
the behavior.
