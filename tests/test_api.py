# tests/test_api.py (API)

"""
Integration tests for FastAPI endpoints.
"""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_discount_endpoint_success() -> None:
    """
    API should return correct discount response.
    """
    response = client.get(
        "/discount",
        params={"category": "shoes", "time": "09:00"}
    )

    assert response.status_code == 200
    assert response.json()["discount"] == 15
    assert response.json()["category"] == "shoes"


def test_discount_outside_promo_hours() -> None:
    """
    API should return 0 discount outside promo hours.
    """
    response = client.get(
        "/discount",
        params={"category": "shoes", "time": "23:00"}
    )

    assert response.status_code == 200
    assert response.json()["discount"] == 0


def test_invalid_time_format_returns_400() -> None:
    """
    API should return 400 for invalid time format.
    """
    response = client.get(
        "/discount",
        params={"category": "shoes", "time": "invalid"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Time must be in HH:MM format"
