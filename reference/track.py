"""Module 3. Log both candidates to MLflow so their results can be compared.

Synthetic data. The runs record fixed rankings: nothing is trained or deployed.

Usage:
    python -m reference.track                    log candidates A and B
    python -m reference.track --with-replay      also log a model that replays each ranking
    python -m reference.track --register RUN_ID  register candidate A, after the discussion
"""

import argparse
import uuid
from collections.abc import Sequence

import mlflow

from reference.evidence import CALLS, CANCELLED, CANDIDATES, CANDIDATES_DIR, COHORT, load_evidence

TRACKING_URI = "sqlite:///workshop.db"
EXPERIMENT = "C17"
REGISTERED_NAME = "C17-D1-rank-replay"
THRESHOLD = 0.5


class RankReplay(mlflow.pyfunc.PythonModel):
    """Return the stored rank of each account. It predicts nothing new."""

    def __init__(self, ranking: Sequence[str]) -> None:
        self.ranks = {account: rank for rank, account in enumerate(ranking, 1)}

    def predict(self, context, model_input, params=None):
        return [self.ranks[account] for account in model_input["account"]]


def log_replay_model(name: str, ranking: Sequence[str]) -> str:
    """Log a replay model for the active run and return its URI."""
    import pandas as pd

    sample = pd.DataFrame({"account": list(ranking[:2])})
    info = mlflow.pyfunc.log_model(
        name=f"rank-{name}",
        python_model=RankReplay(ranking),
        input_example=sample,
        pip_requirements=[f"mlflow=={mlflow.__version__}", f"pandas=={pd.__version__}"],
    )
    if list(mlflow.pyfunc.load_model(info.model_uri).predict(sample)) != [1, 2]:
        raise ValueError("Unexpected ranks")
    return info.model_uri


def log_candidate(name: str, batch: str, with_replay: bool) -> str:
    """Log one candidate as an MLflow run and return the run ID."""
    candidate = CANDIDATES[name]
    record, ranking = load_evidence(name)
    cancellations = len(CANCELLED)
    with mlflow.start_run(run_name=name) as run:
        run_id = run.info.run_id
        mlflow.log_params(
            {
                "batch": batch,
                "candidate": name,
                "cohort": record["cohort"],
                "horizon_days": 30,
                "k": CALLS,
                "eligible": len(COHORT),
                "cancellations": cancellations,
                "threshold": THRESHOLD,
                "synthetic": True,
                "file": candidate.filename,
            }
        )
        mlflow.log_metrics(
            {
                "flagged": candidate.flagged,
                "hits_at_threshold": candidate.hits_at_threshold,
                "recall_at_threshold": candidate.hits_at_threshold / cancellations,
                "hits_at_20": candidate.hits_at_calls,
                "precision_at_20": candidate.hits_at_calls / CALLS,
                "recall_at_20": candidate.hits_at_calls / cancellations,
            }
        )
        mlflow.log_artifact(str(CANDIDATES_DIR / candidate.filename))
        mlflow.log_dict({**record, "run_id": run_id}, "evidence.json")
        if with_replay:
            mlflow.set_tag("replay_uri", log_replay_model(name, ranking))
    print(batch, name, run_id, candidate.filename)
    return run_id


def register(run_id: str, experiment_id: str) -> None:
    """Register the replay model of a finished candidate A run. Changes no traffic."""
    run = mlflow.get_run(run_id)
    eligible = (
        run.info.experiment_id == experiment_id
        and run.info.status == "FINISHED"
        and run.data.params.get("candidate") == "A"
        and "replay_uri" in run.data.tags
    )
    if not eligible:
        raise SystemExit("Choose a completed A run that was logged with --with-replay")
    version = mlflow.register_model(run.data.tags["replay_uri"], REGISTERED_NAME)
    print("Registered only", version.name, version.version)


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--with-replay", action="store_true")
    mode.add_argument("--register", metavar="RUN_ID")
    args = parser.parse_args(argv)

    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_registry_uri(TRACKING_URI)
    experiment = mlflow.set_experiment(EXPERIMENT)
    if args.register:
        register(args.register, experiment.experiment_id)
        return

    batch = uuid.uuid4().hex[:10]
    run_ids = {name: log_candidate(name, batch, args.with_replay) for name in CANDIDATES}
    if args.with_replay:
        print("After discussion only: python -m reference.track --register", run_ids["A"])


if __name__ == "__main__":
    main()
