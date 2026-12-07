# long-horizon-tasks

> Reference implementation of **long-horizon coding tasks** — the kind used to
> evaluate advanced AI coding agents — complete with seeded bugs and a
> **deterministic verifier**.

This repository demonstrates how I author realistic, investigation-heavy
engineering tasks and the verifiers that grade them. It contains two complete,
self-contained example tasks, each containerized and graded by deterministic
tests.

## What a long-horizon task needs

A good long-horizon task satisfies five concerns:

| Concern | How this repo satisfies it |
| --- | --- |
| **Investigation depth** | Each bug lives behind a public API and across modules (`service.py` → `tax.py` / `sorting.py`); an agent has to trace the call path and understand how data flows through it. |
| **Deterministic reproduction** | Every bug reproduces on every run; the verifier is a plain `pytest` run with no flakiness, timing, or network. |
| **Behavioral verification** | Tests assert on outputs, never on variable names or source text, so any correct implementation passes. |
| **Mergeability** | Each fix is scoped and keeps the existing pass-to-pass suite green — exactly what a reviewer would accept. |
| **Reward-hack resistance** | Fail-to-pass suites cover multiple inputs, so hardcoding one expected value or deleting a test cannot produce a green run. |

## The example tasks

### `checkout-sales-tax` — mixed-cart tax bug

A cart that mixes **taxable** and **tax-exempt** line items is overcharged
sales tax, while all-taxable and all-exempt carts are correct. The bug is a
subtotal that sums the whole cart instead of only taxable items.

### `orders-pagination` — numeric sorting bug

The order-listing API returns multi-digit totals in the wrong order when
sorting by `total`. The bug compares totals lexicographically (as strings)
instead of numerically.

Each task ships with:

- `PROMPT.md` — the concise prompt handed to the agent (it does not reveal the answer).
- `src/` — the codebase with the seeded bug.
- `tests/` — the verifier: `test_fail_to_pass.py` (red → green) and `test_pass_to_pass.py` (regression).
- `solution/` — the maintainer-accepted fix, kept separate for grading and CI.

`verifier/run.py` discovers every task and prints a per-task + overall verdict.

## Run it

With Docker (recommended, reproducible):

```bash
docker compose up --build
```

Or locally:

```bash
pip install -r requirements.txt
python verifier/run.py
```

## Layout

```
long-horizon-tasks/
├── tasks/
│   ├── checkout-sales-tax/
│   │   ├── PROMPT.md
│   │   ├── src/checkout/
│   │   └── tests/
│   └── orders-pagination/
│       ├── PROMPT.md
│       ├── src/orders/
│       └── tests/
├── solution/
│   ├── checkout/tax.py
│   └── orders/sorting.py
├── verifier/
│   └── run.py
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```
