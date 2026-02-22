# app/core/logging_config.py

import logging


def setup_logging() -> None:
    """
    Configure application-wide logging.

    This sets:
    - Global log level
    - Log message format
    - Timestamp format

    Should be called once at application startup.
    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
