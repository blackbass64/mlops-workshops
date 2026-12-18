"""Tests for the scoring service. Module 6 breaks ``adapter`` on purpose."""

import pytest
from fastapi.testclient import TestClient

from reference.service import app

client = TestClient(app)


def adapter(row: dict[str, int]) -> int:
    """Pick the tenure value that the service receives from the source row."""
    return row["months"]


def test_reference_customer_keeps_its_score():
    tenure = adapter({"days": 61, "months": 2})
    response = client.post("/score", json={"contract": "monthly", "tenure_months": tenure})
    assert response.status_code == 200
    assert response.json() == {"score": 0.9723, "version": "replay-v1"}


@pytest.mark.parametrize(
    ("payload", "status"),
    [
        ({"tenure_months": 2}, 422),
        ({"contract": "monthly", "tenure_months": -1}, 422),
        ({"contract": "monthly", "tenure_months": 3}, 404),
    ],
    ids=["missing contract", "negative tenure", "no stored example"],
)
def test_request_the_service_cannot_answer(payload, status):
    assert client.post("/score", json=payload).status_code == status


@pytest.mark.parametrize(
    ("contract", "tenure", "expected"),
    [("monthly", 61, 0.0), ("annual", 2, 0.25)],
    ids=["days sent as months", "annual contract"],
)
def test_valid_request_returns_stored_score(contract, tenure, expected):
    response = client.post("/score", json={"contract": contract, "tenure_months": tenure})
    assert response.json()["score"] == expected
