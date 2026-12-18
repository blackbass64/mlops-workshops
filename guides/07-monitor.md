# Module 7 · Monitor

**Question.** May sees far fewer new customers in her queue. Every request succeeds and the service is fast. Do new customers still arrive, and what does the system think they are?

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
uv run python -m reference.drift
```

Open `c17-drift.html` in a browser and find `tenure_months`.

## Compare

The report flags drift on `tenure_months`. In the reference window 90 of 100 requests have a tenure of 2 and 10 have 61. Today 45 have 2 and 55 have 61.

That answers May. The same number of requests arrives, but half as many look like new customers, so they score low and drop out of her top 20. The report cannot say why. A unit error and a campaign that brings back long-term customers produce the same chart. Compare the feed with verified signup dates to tell them apart.

The data in this demo has only two values per window. Look at the two distributions before you trust the flag.

## Tell May

Write a 30-second update that May can act on. You do not need the cause to send it.

| Part | Your sentence |
|---|---|
| What we see | |
| What we do not know | |
| What we are checking | |
| What you do meanwhile | |

## Discuss

- Drift says the input changed. Does it say the model is worse? Is it a reason to retrain?
- Real outcomes arrive after 30 days. What can you watch on day 1?
- Who should get this alert: the engineer on call, the data owner, or May?

Delete `c17-drift.html` when you finish.
