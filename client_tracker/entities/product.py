"""Product entity model."""

from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field


class Product(BaseModel):
    """A product record.

    Attributes:
        id: Optional id of the product.
        price: Optional unit price (double).
        name: Product name.
        description: Optional product description.
        rating: Optional average rating (read-only from API).
        numberOfRatings: Optional number of ratings (read-only from API).
        transaction: Optional last transaction that included this product (read-only).
        productReviews: Optional list of reviews for this product (read-only).
        active: Optional active flag.
    """

    id: Optional[int] = Field(
        default=None,
        ge=1,
        description="Unique identifier of the product.",
    )
    price: Optional[float] = Field(
        default=None,
        ge=0,
        description="Unit price for the product.",
    )
    name: str = Field(
        ...,
        min_length=1,
        description="Product display name.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Long-form product description.",
    )
    rating: Optional[int] = Field(
        default=None,
        ge=0,
        description="Current aggregated product rating (read-only from API).",
    )
    numberOfRatings: Optional[int] = Field(
        default=None,
        ge=0,
        description="How many ratings have been applied to this product (read-only from API).",
    )
    transaction: Optional["Transaction"] = Field(
        default=None,
        description="Related transaction data (read-only from API).",
    )
    productReviews: Optional[List["Review"]] = Field(
        default=None,
        description="Reviews associated with this product (read-only from API).",
    )
    active: Optional[bool] = Field(
        default=None,
        description="Whether the product is currently active.",
    )
