import logging
from fastapi import FastAPI, Depends
from app.core.logging_config import setup_logging
from app.enums.category import Category
from app.models.schemas import DiscountResponse
from app.dependencies import get_promo_service
from app.services.promo_service import PromoService
from app.exceptions.handlers import invalid_time_exception_handler
from app.exceptions.custom_exceptions import InvalidTimeFormatException

# Setup logging first
setup_logging()

logger = logging.getLogger(__name__)

app = FastAPI(title="Promo Discount API")

app.add_exception_handler(
    InvalidTimeFormatException,
    invalid_time_exception_handler
)


@app.get("/discount", response_model=DiscountResponse)
def calculate_discount(
    category: Category,
    time: str,
    service: PromoService = Depends(get_promo_service)
):
    """
    Calculate discount endpoint.
    """
    logger.info(
        f"Incoming request: category={category}, time={time}"
    )

    discount = service.get_discount(category, time)

    return DiscountResponse(
        category=category,
        time=time,
        discount=discount
    )
