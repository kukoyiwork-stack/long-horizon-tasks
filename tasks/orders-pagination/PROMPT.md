# Task: fix order sorting

The order-listing API sorts orders incorrectly when asked to sort by `total`:
multi-digit totals come back in the wrong order. Sorting by `id` works.

Find the root cause and fix it so `total` is sorted numerically. Add or update
tests to cover multi-digit totals.

The `tests/` directory in this task contains fixtures you can use to reproduce
the behavior.
