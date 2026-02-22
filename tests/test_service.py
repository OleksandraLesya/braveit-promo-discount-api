# tests/test_service.py(unit)

"""
Unit tests for PromoService business logic.
"""

import pytest
from app.services.promo_service import PromoService
from app.enums.category import Category
from app.exceptions.custom_exceptions import InvalidTimeFormatException


@pytest.fixture
def service() -> PromoService:
    """
    Provides a PromoService instance for testing.
    """
    return PromoService()


def test_shoes_morning_discount(service: PromoService) -> None:
    """
    Shoes should receive 15% discount between 08:00 and 12:00.
    """
    result = service.get_discount(Category.SHOES, "09:00")
    assert result == 15


def test_jackets_afternoon_discount(service: PromoService) -> None:
    """
    Jackets should receive 30% discount between 12:00 and 18:00.
    """
    result = service.get_discount(Category.JACKETS, "15:00")
    assert result == 30


def test_pants_evening_discount(service: PromoService) -> None:
    """
    Pants should receive 10% discount between 18:00 and 22:00.
    """
    result = service.get_discount(Category.PANTS, "19:00")
    assert result == 10


def test_outside_promo_hours(service: PromoService) -> None:
    """
    Any category outside promo hours should return 0%.
    """
    result = service.get_discount(Category.SHOES, "23:00")
    assert result == 0


def test_invalid_time_format(service: PromoService) -> None:
    """
    Invalid time format should raise InvalidTimeFormatException.
    """
    with pytest.raises(InvalidTimeFormatException):
        service.get_discount(Category.SHOES, "invalid")
