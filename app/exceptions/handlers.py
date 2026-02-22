# app/exceptions/handlers.py

import logging
from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import InvalidTimeFormatException

logger = logging.getLogger(__name__)


async def invalid_time_exception_handler(
    request: Request,
    exc: InvalidTimeFormatException
):
    """
    Handle invalid time format errors.
    """
    logger.error(
        f"Invalid time format at {request.url}: {exc}"
    )

    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )
