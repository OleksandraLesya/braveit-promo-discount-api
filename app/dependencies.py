# app/dependencies.py

from app.services.promo_service import PromoService


def get_promo_service() -> PromoService:
    """
    Dependency provider for PromoService.

    Enables testability and loose coupling.
    """
    return PromoService()
