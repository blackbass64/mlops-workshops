"""Module 2. Replay the stored scores for customer C17.

Synthetic data. No model is loaded or fitted: the two scores were recorded
earlier so that every laptop prints the same numbers.

Usage:
    python -m reference.replay baseline
    python -m reference.replay incoming
    python -m reference.replay check 2
"""

import argparse
from collections.abc import Sequence

CONTRACT = "monthly"
NAMED_TENURES = {"baseline": 2, "incoming": 61}
STORED_SCORES = {2: 0.9723, 61: 0.0}


def parse_tenure(argv: Sequence[str] | None = None) -> int:
    """Return the tenure value the model receives for the chosen case."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("case", choices=(*NAMED_TENURES, "check"), nargs="?", default="baseline")
    parser.add_argument("value", type=int, nargs="?", help="tenure to try, only with check")
    args = parser.parse_args(argv)
    if (args.case == "check") != (args.value is not None):
        parser.error("Supply an integer only with check")
    tenure = args.value if args.case == "check" else NAMED_TENURES[args.case]
    if tenure < 0:
        parser.error("Negative input")
    return tenure


def main(argv: Sequence[str] | None = None) -> None:
    tenure = parse_tenure(argv)
    if tenure not in STORED_SCORES:
        raise SystemExit(f"No stored result for tenure={tenure}. This replay only stores 2 and 61.")
    row = {"tenure": tenure, "contract": CONTRACT}
    print("Synthetic replay C17", row, "score:", STORED_SCORES[tenure])


if __name__ == "__main__":
    main()
