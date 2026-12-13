
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_currency_conversion():
    response = client.post(
        "/convert",
        json={
            "amount": 10,
            "from_currency": "USD",
            "to_currency": "INR"
        }
    )

    assert response.status_code == 200
    assert response.json()["converted_amount"] == 900


def test_invalid_currency():
    response = client.post(
        "/convert",
        json={
            "amount": 10,
            "from_currency": "ABC",
            "to_currency": "INR"
        }
    )

    assert response.status_code == 400
