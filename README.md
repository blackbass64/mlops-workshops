# MLOps Foundations: workshop code

Starter and reference code for the one-day workshop **MLOps Foundations for Software Engineers**.

You follow one customer, **C17**, through an ML system. Every morning the system scores customers for churn risk, and May, who runs the retention team, gets a call list at 09:00. One day C17 drops off the list. The model did not change. Your job is to find out what did, and to build the checks that catch it next time.

> [!NOTE]
> All data, scores and outcomes in this repository are synthetic. Nothing here trains a model. The scripts replay stored results so that everyone in the room sees the same numbers.

## The system

```mermaid
flowchart LR
    D[Data] --> F[Features] --> T[Train] --> E[Evaluate and register] --> R[Release]
    R --> B[Serve in a batch] --> M1[May's 09:00 list]
    R --> O[Serve online] --> M2[Call center]
    M1 --> Mon[Monitor]
    M2 --> Mon
    Mon -. fix data .-> D
    Mon -. train again .-> T
    Mon -. roll back .-> R
```

## Set up before class

You need Git and Python 3.12. Docker is optional and only used in Module 5.

**With [uv](https://docs.astral.sh/uv/) (recommended).** uv installs the right Python for you.

```bash
git clone https://github.com/blackbass64/mlops-workshops.git
cd mlops-workshops
uv sync --all-extras
uv run python check.py
```

**With pip.**

```bash
git clone https://github.com/blackbass64/mlops-workshops.git
cd mlops-workshops
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements-all.txt
python check.py
```

`check.py` runs one step from each module. You are ready when it ends like this:

```text
Python 3.12
  PASS  Module 2  replay
  PASS  Module 3  evidence
  PASS  Module 4  service tests
  PASS  Module 8  recover
  PASS  Module 3  MLflow  (optional)
  PASS  Module 5  Docker  (optional)
  PASS  Module 7  Evidently  (optional)

Ready for class.
```

`SKIP` on an optional line is fine. You can still do that module on paper.

> [!TIP]
> Every activity also works on paper cards. If a tool takes more than three minutes to fix in class, switch to the cards and keep going.

## Modules

Run every command from the repository root. The guides and the class slides write each command with `uv run` in front. With pip, activate `.venv` first and leave out `uv run`.

| Module | Question | Tool | Guide |
|---|---|---|---|
| 1 | Where can a correct model still give a wrong answer? | Paper | No code |
| 2 | Why did C17 leave the list? | Python | [Check the features](guides/02-features.md) |
| 3 | Which model should get the 20 calls? | MLflow | [Evaluate and register](guides/03-evaluate.md) |
| 4 | What should the service refuse? | FastAPI | [Serve](guides/04-serve.md) |
| 5 | Who can reach which version? | Docker | [Release](guides/05-release.md) |
| 6 | What stops a bad change before release? | pytest, GitHub Actions | [Automate the checks](guides/06-ci.md) |
| 7 | Is the input still the input we trained on? | Evidently | [Monitor](guides/07-monitor.md) |
| 8 | When is the list safe to send again? | Python | [Recover](guides/08-recover.md) |

Each guide has the same four parts: predict, run, compare, discuss. Write down your prediction before you run anything. The prediction is the exercise.

## What is in this repository

```text
reference/     Working code for every module. Read it, run it, break it.
starter/       The Module 4 exercise. Its tests fail until you fix the service.
guides/        One short guide per module.
check.py       Checks that your laptop is ready.
pyproject.toml Dependencies and the ruff and pytest settings.
Dockerfile     The Module 5 image.
.github/       The Module 6 pipeline. It runs on every push.
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or use uv. |
| `check.py` prints `FAIL` | Install again in a fresh `.venv`. With pip, check that the environment is active. |
| `ModuleNotFoundError: No module named 'reference'` | Run the command from the repository root. |
| Port 8000 or 8080 is in use | Add `--port 8001` to the `uvicorn` command, or change the host port in `docker run`. |
| MLflow or Evidently does not import | Install with `requirements-all.txt` or `uv sync --all-extras`. Evidently 0.7 needs pandas 2. |
| Docker is not running | Start Docker Desktop, or do Module 5 on paper. |

Tested on macOS with Python 3.12. Other systems should work but were not tested before class.

## Clean up

The demos write a few local files: `workshop.db`, `mlruns/`, `mlartifacts/` and `c17-drift.html`. Git ignores them. Delete them when you finish.

## Contributing to the code

Format and lint before you commit. CI runs the same two commands.

```bash
uv run ruff format .
uv run ruff check .
```
