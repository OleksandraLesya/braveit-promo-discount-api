# app/services/promo_service.py

import logging
from app.domain.time_range import TimeRange
from app.domain.discount_rule import DiscountRule
from app.enums.category import Category

logger = logging.getLogger(__name__)


class PromoService:
    """
    Service responsible for calculating product discounts.
    """

    def __init__(self) -> None:
        logger.info("Initializing PromoService")

        self.promo_hours = TimeRange("08:00", "22:00")

        self.rules = [
            DiscountRule(Category.SHOES, "08:00", "12:00", 15),
            DiscountRule(Category.JACKETS, "12:00", "18:00", 30),
            DiscountRule(Category.PANTS, "18:00", "22:00", 10),
        ]

    def get_discount(self, category: Category, time_str: str) -> int:
        """
        Calculate discount based on category and time.
        """
        logger.info(
            f"Calculating discount for category={category}, time={time_str}"
        )

        current_time = TimeRange.parse_time(time_str)

        if not self.promo_hours.contains(current_time):
            logger.warning(
                f"Request outside promo hours: {time_str}"
            )
            return 0

        for rule in self.rules:
            if rule.applies(category, current_time):
                return rule.discount

        logger.info("No matching discount rule found")
        return 0
