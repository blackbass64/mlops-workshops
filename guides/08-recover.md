# Module 8 · Recover

**Question.** The list is on hold. When is it safe to send it to May again?

## Predict

Three things happen in order:

1. The old model is restored. C17 still arrives as 61.
2. C17 is fixed to 2. One other customer now has a missing value.
3. All 100 customers are present and verified.

Write down `HOLD` or `READY` for each step.

## Run

```bash
uv run python -m reference.recover
```

## Compare

```text
61 100 HOLD
2 99 HOLD
2 100 READY FOR MAY
```

Each line shows the tenure C17 arrived with, the number of customers with a value, and the decision.

- Step 1 holds. Rolling back the model fixes nothing, because the model was never the problem.
- Step 2 holds. Fixing C17 is not enough when another row is incomplete.
- Step 3 passes. Every input matches the approved reference, and the top 20 comes out in the same order.

Read `decide()` in `reference/recover.py`. Each named condition is one release rule.

## Discuss

- Which evidence would you show May before sending the list?
- Who approves the release, and where is that written down?
- Which check from today would have caught this at 08:00 instead of 09:00?
