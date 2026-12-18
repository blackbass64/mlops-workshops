"""Tests for the Module 4 exercise. Do not change them: change the service."""

import pytest
from fastapi.testclient import TestClient

from starter.service import app

client = TestClient(app)
GOOD_REQUEST = {"contract": "monthly", "tenure_months": 2}


def test_good_request_returns_the_stored_score():
    response = client.post("/score", json=GOOD_REQUEST)
    assert response.status_code == 200
    assert response.json() == {"score": 0.9723, "version": "replay-v1"}


@pytest.mark.parametrize(
    "change",
    [
        {"tenure_months": -1},
        {"tenure_months": "2"},
        {"contract": "weekly"},
        {"tenure_days": 61},
    ],
    ids=["negative tenure", "tenure sent as text", "unknown contract", "unexpected field"],
)
def test_bad_request_is_rejected(change):
    response = client.post("/score", json={**GOOD_REQUEST, **change})
    assert response.status_code == 422
