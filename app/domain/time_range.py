# app/domain/time_range.py

import logging
from datetime import datetime, time
from app.exceptions.custom_exceptions import InvalidTimeFormatException

logger = logging.getLogger(__name__)


class TimeRange:
    """
    Represents a time interval and provides validation utilities.
    """

    def __init__(self, start: str, end: str) -> None:
        self.start = datetime.strptime(start, "%H:%M").time()
        self.end = datetime.strptime(end, "%H:%M").time()

    @staticmethod
    def parse_time(time_str: str) -> time:
        """
        Parse string into time object.

        :raises InvalidTimeFormatException: if invalid format
        """
        try:
            parsed = datetime.strptime(time_str, "%H:%M").time()
            logger.debug(f"Successfully parsed time: {parsed}")
            return parsed
        except ValueError:
            logger.error(f"Invalid time format received: {time_str}")
            raise InvalidTimeFormatException(
                "Time must be in HH:MM format"
            )

    def contains(self, current: time) -> bool:
        """
        Check whether time is within range.
        """
        return self.start <= current <= self.end
