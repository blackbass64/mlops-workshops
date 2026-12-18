# Module 2 · Check the features

**Question.** C17 joined two months ago and was on yesterday's list. Today C17 is gone. The model file is the same. Why?

## Predict

The model expects `tenure` in months. Today's feed sends the number of days since C17 joined, which is 61. Write down what you expect the score to be for 2 and for 61.

## Run

```bash
uv run python -m reference.replay baseline
uv run python -m reference.replay incoming
```

## Compare

```text
Synthetic replay C17 {'tenure': 2, 'contract': 'monthly'} score: 0.9723
Synthetic replay C17 {'tenure': 61, 'contract': 'monthly'} score: 0.0
```

Both runs succeed. Nothing crashes and nothing is logged as an error.

Now test your own fix. Replace `N` with the value the model should have received:

```bash
uv run python -m reference.replay check N
```

The replay stores results for 2 and 61 only. Any other value prints `No stored result`.

## Discuss

- The value 61 is a valid number. Which rule would have stopped it?
- Where should that rule run: in the feed, before scoring, or in the model?
- What should happen to today's list when the rule fails?
