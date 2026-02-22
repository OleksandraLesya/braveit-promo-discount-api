# app/domain/discount_rule.py

import logging
from datetime import time
from app.domain.time_range import TimeRange
from app.enums.category import Category

logger = logging.getLogger(__name__)


class DiscountRule:
    """
    Represents a discount rule for a specific category
    within a defined time range.
    """

    def __init__(
        self,
        category: Category,
        start: str,
        end: str,
        discount: int
    ) -> None:
        self.category = category
        self.time_range = TimeRange(start, end)
        self.discount = discount

    def applies(self, category: Category, current_time: time) -> bool:
        """
        Determine whether this rule applies.
        """
        applies = (
            self.category == category and
            self.time_range.contains(current_time)
        )

        if applies:
            logger.info(
                f"Rule applied: category={category}, discount={self.discount}"
            )

        return applies
