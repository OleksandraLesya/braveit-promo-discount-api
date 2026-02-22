# app/models/schemas.py

from pydantic import BaseModel, Field
from app.enums.category import Category


class DiscountResponse(BaseModel):
    """
    Response schema for discount calculation.
    """

    category: Category = Field(
        ...,
        json_schema_extra={"example": "shoes"}
    )
    time: str = Field(
        ...,
        json_schema_extra={"example": "09:30"}
    )
    discount: int = Field(
        ...,
        json_schema_extra={"example": 15}
    )
