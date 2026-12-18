"""Module 4 exercise. Tighten the request contract of this service.

Synthetic data. The service looks up three stored scores. No model is deployed.

Run the tests, then edit ``ScoreRequest`` until all of them pass:
    python -m pytest starter
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

VERSION = "replay-v1"
SCORES: dict[tuple[str, int], float] = {
    ("monthly", 2): 0.9723,
    ("monthly", 61): 0.0,
    ("annual", 2): 0.25,
}

app = FastAPI(title="C17 synthetic replay (starter)")


class ScoreRequest(BaseModel):
    # TODO Module 4: this contract accepts requests it should reject.
    contract: str
    tenure_months: int


class ScoreResponse(BaseModel):
    score: float
    version: str


@app.post("/score")
def score(request: ScoreRequest) -> ScoreResponse:
    key = (request.contract, request.tenure_months)
    if key not in SCORES:
        raise HTTPException(status_code=404, detail="No synthetic example")
    return ScoreResponse(score=SCORES[key], version=VERSION)
