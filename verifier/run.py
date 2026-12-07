"""Deterministic verifier for the checkout-sales-tax task.

Runs the fail-to-pass and pass-to-pass suites independently and prints a single
verdict:

* fail-to-pass — must be RED on the seeded code and GREEN on a genuine fix;
* pass-to-pass — must stay GREEN before and after, catching regressions.

A solution only counts as solved when both suites pass. The fail-to-pass
assertions are parametrized over multiple regions and carts, so a reward-hacking
shortcut (e.g. hardcoding one expected value, or deleting a test) still fails.
"""

import subprocess
import sys

F2P = "tasks/checkout-sales-tax/tests/test_fail_to_pass.py"
P2P = "tasks/checkout-sales-tax/tests/test_pass_to_pass.py"


def _run(path: str) -> int:
    return subprocess.run(
        [sys.executable, "-m", "pytest", path, "-q", "--tb=short"]
    ).returncode


def main() -> int:
    print("verifier: running fail-to-pass suite ...")
    f2p = _run(F2P)
    print("verifier: running pass-to-pass suite ...")
    p2p = _run(P2P)

    if f2p == 0 and p2p == 0:
        print("VERDICT: SOLVED (both suites green)")
        return 0
    print("VERDICT: UNSOLVED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
