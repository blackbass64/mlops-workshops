# Module 3 · Evaluate and register

**Question.** Two candidates were scored on the same 100 customers. Twelve of those customers cancelled. May's team can make 20 calls. Which candidate gets the calls?

## Predict

Choose A or B from the paper cards and write down your reason **before** you open MLflow. The tool records a decision. It does not make one.

## Run

First check which file is which:

```bash
uv run python -m reference.evidence
```

This prints each candidate file with its SHA-256 hash. The file names are `model_backup.json` and `model_final.json`. The name does not tell you which one is better.

Then log both candidates and open the UI:

```bash
uv run python -m reference.track
uv run mlflow ui --backend-store-uri sqlite:///workshop.db --port 5001
```

Open http://127.0.0.1:5001, choose the experiment **C17**, select both runs and click **Compare**.

## Compare

| Metric | A | B |
|---|---:|---:|
| `hits_at_threshold` (score above 0.50) | 9 of 22 | 10 of 35 |
| `hits_at_20` | 8 | 7 |
| `precision_at_20` | 0.40 | 0.35 |
| `recall_at_20` | 0.667 | 0.583 |

Both runs share one `batch` value and the same cohort, `D1`. Open a run, then **Artifacts**, then `evidence.json`. It holds the file name, the hash and the run ID.

## Discuss

- B finds more cancellations at the 0.50 threshold. Why is that the wrong number for May?
- A teammate sends you `model_final.json`. How do you prove it is the file that was evaluated?
- Registering a model and deploying a model are two decisions. Who makes each one?

## Optional: register after the discussion

```bash
uv run python -m reference.track --with-replay
uv run python -m reference.track --register RUN_ID
```

The first command prints the run ID to use. Registration only names a version. It changes no traffic.

Stop the UI with `Ctrl+C`.
