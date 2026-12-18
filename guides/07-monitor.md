# Module 7 · Monitor

**Question.** Every request succeeds and the service is fast. Is anything wrong?

## Predict

Two windows of 100 requests use the same model version:

```text
reference  success=100 p95_ms=90 tenure_ge_60_months=10
today      success=100 p95_ms=92 tenure_ge_60_months=55
```

Write down which numbers describe the system and which describe the input. Which one would page an engineer today?

## Run

This part needs Evidently. Without it, use the paper report from class.

```bash
python -m reference.drift
```

Open `c17-drift.html` in a browser and find `tenure_months`.

## Compare

The report flags drift on `tenure_months`. In the reference window 10 of 100 customers have a tenure of 61. Today 55 of 100 do.

The data in this demo has only two values per window. Look at the two distributions before you trust the flag.

## Discuss

- Drift says the input changed. Does it say the model is worse?
- Real outcomes arrive after 30 days. What can you watch on day 1?
- Who should get this alert: the engineer on call, the data owner, or May?

Delete `c17-drift.html` when you finish.
