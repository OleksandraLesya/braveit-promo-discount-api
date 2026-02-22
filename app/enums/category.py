# app/enums/category.py

from enum import Enum


class Category(str, Enum):
    """
    Enumeration of available product categories.

    Using Enum ensures strict validation and prevents invalid values.
    """

    SHOES = "shoes"
    JACKETS = "jackets"
    PANTS = "pants"
