"""Module 4. A scoring service with a strict request contract.

Synthetic data. The service looks up three stored scores. No model is deployed.

Usage:
    python -m uvicorn reference.service:app
"""

from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

VERSION = "replay-v1"
SCORES: dict[tuple[str, int], float] = {
    ("monthly", 2): 0.9723,
    ("monthly", 61): 0.0,
    ("annual", 2): 0.25,
}

app = FastAPI(title="C17 synthetic replay")


class ScoreRequest(BaseModel):
    """What a caller must send. Anything else is rejected with 422."""

    model_config = ConfigDict(extra="forbid")

    contract: Literal["monthly", "annual"]
    tenure_months: int = Field(ge=0, strict=True)


class ScoreResponse(BaseModel):
    score: float
    version: str


@app.post("/score")
def score(request: ScoreRequest) -> ScoreResponse:
    key = (request.contract, request.tenure_months)
    if key not in SCORES:
        raise HTTPException(status_code=404, detail="No synthetic example")
    return ScoreResponse(score=SCORES[key], version=VERSION)
