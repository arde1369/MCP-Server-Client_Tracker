"""Review entity model."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field


class Review(BaseModel):
    """A product review written by a client.

    Attributes:
        id: Optional id of the review (read-only from API).
        rating: Rating value (integer).
        description: Optional text description of the review.
        client: Optional client who submitted the review (read-only from API).
        product: Optional product that is being reviewed.
    """

    id: Optional[int] = Field(
        default=None,
        ge=1,
        description="Unique identifier of the review (read-only from API).",
    )
    rating: int = Field(
        ...,
        ge=0,
        description="Review rating value.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Free-form text description of the review.",
    )
    client: Optional["Client"] = Field(
        default=None,
        description="Client who authored the review (read-only from API).",
    )
    product: Optional["Product"] = Field(
        default=None,
        description="Product being reviewed.",
    )
