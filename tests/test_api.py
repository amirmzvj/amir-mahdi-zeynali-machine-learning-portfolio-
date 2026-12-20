"""Contract tests for the FastAPI housing-price service in api/app.py.

Contract: ``app`` object, ``GET /health``, and ``POST /predict`` taking
med_inc, house_age, ave_rooms, ave_bedrms, population, ave_occup, latitude,
longitude and returning ``predicted_price_usd``.
"""

import pytest
from fastapi.testclient import TestClient

from api.app import app

VALID_PAYLOAD = {
    "med_inc": 3.87,
    "house_age": 28.0,
    "ave_rooms": 5.43,
    "ave_bedrms": 1.1,
    "population": 1425.0,
    "ave_occup": 3.07,
    "latitude": 35.63,
    "longitude": -119.57,
}


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, dict)
    status = str(body.get("status", "")).lower()
    assert status in {"ok", "healthy", "up"} or body.get("ok") is True, body


def test_predict_valid_payload(client):
    response = client.post("/predict", json=VALID_PAYLOAD)
    assert response.status_code == 200, response.text
    body = response.json()
    assert "predicted_price_usd" in body, body
    price = body["predicted_price_usd"]
    assert isinstance(price, (int, float))
    # California median house values: sanity band, not an exact-value check.
    assert 10_000 < price < 2_000_000


@pytest.mark.parametrize(
    "payload",
    [
        {},  # everything missing
        {k: v for k, v in VALID_PAYLOAD.items() if k != "med_inc"},  # one missing
        {**VALID_PAYLOAD, "med_inc": "not-a-number"},  # wrong type
        {**VALID_PAYLOAD, "latitude": None},  # null value
    ],
    ids=["empty", "missing-field", "wrong-type", "null-value"],
)
def test_predict_invalid_payload_returns_422(client, payload):
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
