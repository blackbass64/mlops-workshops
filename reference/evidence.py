"""Module 3. Check the two candidate files and print their SHA-256 hashes.

Synthetic data. Each candidate file is a fixed ranking of the 100 customers in
cohort D1, most at risk first. Nothing here trains or loads a model.

Usage:
    python -m reference.evidence
"""

import hashlib
import json
from pathlib import Path
from typing import Any, NamedTuple

CANDIDATES_DIR = Path(__file__).parent / "candidates"
COHORT = {f"D{i:03}" for i in range(1, 101)}
CANCELLED = {f"D{i:03}" for i in range(1, 13)}
CALLS = 20


class Candidate(NamedTuple):
    """Published results for one candidate on cohort D1."""

    filename: str
    flagged: int
    hits_at_threshold: int
    hits_at_calls: int


CANDIDATES = {
    "A": Candidate("model_backup.json", flagged=22, hits_at_threshold=9, hits_at_calls=8),
    "B": Candidate("model_final.json", flagged=35, hits_at_threshold=10, hits_at_calls=7),
}


def load_evidence(name: str) -> tuple[dict[str, Any], list[str]]:
    """Return the evidence record and the ranking for candidate ``name``.

    Raises ValueError when the file does not reproduce the published results,
    so a swapped or edited file cannot pass as the evaluated one.
    """
    candidate = CANDIDATES[name]
    raw = (CANDIDATES_DIR / candidate.filename).read_bytes()
    ranking: list[str] = json.loads(raw)
    if len(ranking) != len(COHORT) or set(ranking) != COHORT:
        raise ValueError("Wrong D1 cohort")
    hits = (
        len(CANCELLED.intersection(ranking[: candidate.flagged])),
        len(CANCELLED.intersection(ranking[:CALLS])),
    )
    if hits != (candidate.hits_at_threshold, candidate.hits_at_calls):
        raise ValueError("Unexpected D1 results")
    record = {
        "candidate": name,
        "filename": candidate.filename,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "cohort": "D1",
        "synthetic": True,
        "kind": "fixed rank replay",
    }
    return record, ranking


def main() -> None:
    for name in CANDIDATES:
        record, _ = load_evidence(name)
        print(record["filename"], record["sha256"])


if __name__ == "__main__":
    main()
