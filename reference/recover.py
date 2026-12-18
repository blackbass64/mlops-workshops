"""Module 8. Decide whether today's batch is safe to release to May.

Synthetic data. A batch maps each customer ID to the tenure the model would
receive. The approved reference is the last batch that May's team verified.

Usage:
    python -m reference.recover
"""

from reference.service import SCORES

QUEUE_SIZE = 20
HOLD = "HOLD"
READY = "READY FOR MAY"

Batch = dict[str, int | None]

REFERENCE: Batch = {f"C{i:02}": 2 if i < 90 else 61 for i in range(100)}


def top_of_queue(batch: Batch) -> list[str]:
    """Return the customers May calls first. Ties go to the lower customer ID."""
    scores = {customer: SCORES["monthly", tenure] for customer, tenure in batch.items()}
    return sorted(scores, key=lambda customer: (-scores[customer], customer))[:QUEUE_SIZE]


def decide(batch: Batch) -> str:
    """Apply the three release rules in order and return the decision."""
    every_customer_has_a_value = batch.keys() == REFERENCE.keys() and None not in batch.values()
    if not every_customer_has_a_value:
        return HOLD
    inputs_match_the_reference = batch == REFERENCE
    if not inputs_match_the_reference:
        return HOLD
    queue_matches_the_reference = top_of_queue(batch) == top_of_queue(REFERENCE)
    return READY if queue_matches_the_reference else HOLD


def main() -> None:
    steps: list[Batch] = [
        {**REFERENCE, "C17": 61},
        {**REFERENCE, "C08": None},
        dict(REFERENCE),
    ]
    for batch in steps:
        present = sum(value is not None for value in batch.values())
        print(batch["C17"], present, decide(batch))


if __name__ == "__main__":
    main()
