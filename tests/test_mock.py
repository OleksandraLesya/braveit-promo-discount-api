# tests/test_mock.py (mock dependency)

"""
Tests demonstrating dependency override using mock service.
"""

from fastapi.testclient import TestClient

from app.main import app
from app.dependencies import get_promo_service
from app.enums.category import Category


class MockPromoService:
    """
    Mock version of PromoService used for testing dependency injection.
    """

    def get_discount(self, category: Category, time: str) -> int:
        """
        Always returns fixed discount for testing purposes.
        """
        return 99


def override_promo_service() -> MockPromoService:
    """
    Dependency override that returns mock service.
    """
    return MockPromoService()


def test_discount_with_mock_dependency() -> None:
    """
    API should use mocked PromoService instead of real one.
    """

    # Override dependency
    app.dependency_overrides[get_promo_service] = override_promo_service

    client = TestClient(app)

    response = client.get(
        "/discount",
        params={"category": "shoes", "time": "09:00"},
    )

    assert response.status_code == 200
    assert response.json()["discount"] == 99

    # Cleanup override (IMPORTANT)
    app.dependency_overrides.clear()
