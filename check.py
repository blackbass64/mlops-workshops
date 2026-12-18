"""Check that this laptop is ready for class.

Runs one step from each module. Core steps must pass. Optional steps are
skipped when their tool is not installed.

Usage:
    python check.py
"""

import shutil
import subprocess
import sys
from typing import NamedTuple

PYTHON = sys.executable
TESTED_PYTHON = (3, 12)
TIMEOUT_SECONDS = 180


class Check(NamedTuple):
    label: str
    command: list[str]
    expected_output: str


CORE = [
    Check("Module 2  replay", [PYTHON, "-m", "reference.replay", "baseline"], "0.9723"),
    Check("Module 3  evidence", [PYTHON, "-m", "reference.evidence"], "model_final.json"),
    Check("Module 4  service tests", [PYTHON, "-m", "pytest", "-q"], "6 passed"),
    Check("Module 8  recover", [PYTHON, "-m", "reference.recover"], "READY FOR MAY"),
]
OPTIONAL = [
    Check("Module 3  MLflow", [PYTHON, "-c", "import mlflow; print('ok')"], "ok"),
    Check("Module 5  Docker", ["docker", "info", "--format", "ok"], "ok"),
    Check("Module 7  Evidently", [PYTHON, "-c", "import evidently; print('ok')"], "ok"),
]


def passes(check: Check) -> bool:
    if not shutil.which(check.command[0]):
        return False
    try:
        done = subprocess.run(
            check.command, capture_output=True, text=True, timeout=TIMEOUT_SECONDS, check=False
        )
    except subprocess.TimeoutExpired:
        return False
    return done.returncode == 0 and check.expected_output in done.stdout


def main() -> None:
    version = sys.version_info[:2]
    note = "" if version == TESTED_PYTHON else "  (tested on 3.12)"
    print(f"Python {version[0]}.{version[1]}{note}")

    failures = 0
    for check in CORE:
        ok = passes(check)
        failures += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {check.label}")
    for check in OPTIONAL:
        print(f"  {'PASS' if passes(check) else 'SKIP'}  {check.label}  (optional)")

    if failures:
        raise SystemExit(
            "\nNot ready. See Troubleshooting in README.md, or use the paper cards in class."
        )
    print("\nReady for class.")


if __name__ == "__main__":
    main()
