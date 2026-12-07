"""Deterministic verifier for every task in this repository.

Discovers each task under `tasks/`, then runs that task's fail-to-pass and
pass-to-pass suites independently. A task is solved only when both suites are
green:

* fail-to-pass — must be RED on the seeded code and GREEN on a genuine fix;
* pass-to-pass — must stay GREEN before and after, catching regressions.

The fail-to-pass assertions are parametrized (or otherwise cover multiple
inputs) so a reward-hacking shortcut — hardcoding one expected value or
deleting a test — still fails.
"""

import subprocess
import sys
from pathlib import Path

TASKS_DIR = Path("tasks")


def _run(path: Path) -> int:
    return subprocess.run(
        [sys.executable, "-m", "pytest", str(path), "-q", "--tb=short"]
    ).returncode


def _suite(path: Path) -> int:
    return _run(path) if path.exists() else 0


def main() -> int:
    solved = True
    for task in sorted(TASKS_DIR.iterdir()):
        tests = task / "tests"
        if not task.is_dir() or not tests.is_dir():
            continue
        f2p = _suite(tests / "test_fail_to_pass.py")
        p2p = _suite(tests / "test_pass_to_pass.py")
        task_solved = f2p == 0 and p2p == 0
        solved = solved and task_solved
        print(
            f"task: {task.name} -> "
            f"fail-to-pass={'PASS' if f2p == 0 else 'FAIL'}, "
            f"pass-to-pass={'PASS' if p2p == 0 else 'FAIL'} "
            f"({'SOLVED' if task_solved else 'UNSOLVED'})"
        )

    print("VERDICT: " + ("ALL SOLVED" if solved else "UNSOLVED"))
    return 0 if solved else 1


if __name__ == "__main__":
    raise SystemExit(main())
