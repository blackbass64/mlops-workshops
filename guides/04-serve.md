# Module 4 · Serve

**Question.** The call center asks for a score while a customer is on the line. What should the service refuse to answer?

C17 switched to an annual contract at noon and calls at 1 p.m. about the first bill. Call center staff see the risk score on screen and use it to decide whether to offer a retention discount. The discount is a fictional detail of this exercise.

## Predict

Look at the five requests below. For each one, write down the status code you expect and whether the answer could mislead May.

| # | Request body |
|---|---|
| 1 | `{"contract": "monthly", "tenure_months": 2}` |
| 2 | `{"tenure_months": 2}` |
| 3 | `{"contract": "monthly", "tenure_months": -1}` |
| 4 | `{"contract": "monthly", "tenure_months": 61}` |
| 5 | `{"contract": "annual", "tenure_months": 2}` |

## Run

```bash
uv run python -m uvicorn reference.service:app
```

Open http://127.0.0.1:8000/docs, expand **POST /score**, click **Try it out** and send each request.

## Compare

| # | Response |
|---|---|
| 1 | 200, score 0.9723, version `replay-v1` |
| 2 | 422, `contract` is missing |
| 3 | 422, `tenure_months` must be 0 or more |
| 4 | 200, score 0.0 |
| 5 | 200, score 0.25 |

Request 4 is the dangerous one. The service accepts it because 61 months is a possible tenure. The schema checks the shape of a request. It cannot check the unit.

Stop the server with `Ctrl+C`.

## Exercise: tighten the contract

`starter/service.py` accepts requests it should reject. Run its tests:

```bash
uv run python -m pytest starter
```

Four tests fail. Edit the `ScoreRequest` class in `starter/service.py` until all five pass. Do not change the tests. Compare your answer with `reference/service.py` when you finish.

## Discuss

- Which of the five responses needs a check that lives outside this service?
- The batch job already scored C17 this morning. At 1 p.m. the customer changes to an annual contract. Reuse the morning score or compute again?
