# long-horizon-tasks

> Reference implementation of a **long-horizon coding task** — the kind used to
> evaluate advanced AI coding agents — complete with a seeded bug and a
> **deterministic verifier**.

This repository demonstrates how I author realistic, investigation-heavy
engineering tasks and the verifiers that grade them. It contains one complete
example task (`checkout-sales-tax`) that is self-contained, containerized, and
graded by deterministic tests.

## What a long-horizon task needs

A good long-horizon task satisfies five concerns:

| Concern | How this repo satisfies it |
| --- | --- |
| **Investigation depth** | The bug lives in `tax.py` behind the public `service.checkout_cart` API; an agent has to trace the call path and understand how taxable vs. tax-exempt line items flow through it. |
| **Deterministic reproduction** | The seeded bug reproduces on every run; the verifier is a plain `pytest` run with no flakiness, timing, or network. |
| **Behavioral verification** | Tests assert on outputs (tax amounts), never on variable names or source text, so any correct implementation passes. |
| **Mergeability** | The fix is scoped to the tax calculation and keeps the existing pass-to-pass suite green — exactly what a reviewer would accept. |
| **Reward-hack resistance** | The fail-to-pass suite is parametrized across regions and carts, so hardcoding one expected value or deleting a test cannot produce a green run. |

## The example task

`tasks/checkout-sales-tax/` is a small checkout service. A cart that mixes
**taxable** and **tax-exempt** line items is overcharged sales tax, while
all-taxable and all-exempt carts are correct.

- `PROMPT.md` — the concise prompt handed to the agent (it does not reveal the answer).
- `src/checkout/` — the codebase (the bug is in `tax.py`).
- `tests/` — the verifier: `test_fail_to_pass.py` (red → green) and `test_pass_to_pass.py` (regression).
- `verifier/run.py` — runs both suites and prints a single verdict.
- `solution/` — the maintainer-accepted fix, kept separate for grading and CI.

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

To see the fail-to-pass suite go red on the seeded bug, then green after the
fix, look at `tasks/checkout-sales-tax/src/checkout/tax.py`.

## Layout

```
long-horizon-tasks/
├── tasks/
│   └── checkout-sales-tax/
│       ├── PROMPT.md
│       ├── src/checkout/
│       └── tests/
├── solution/
│   └── checkout/tax.py
├── verifier/
│   └── run.py
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```
