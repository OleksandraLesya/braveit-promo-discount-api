# app/exceptions/custom_exceptions.py

class InvalidTimeFormatException(Exception):
    """
    Raised when provided time string does not match HH:MM format.
    """
    pass
