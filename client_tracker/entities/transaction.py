"""Transaction entity model."""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class Transaction(BaseModel):
    """A transaction that includes one or more products.

    Attributes:
        id: Optional transaction identifier (read-only from API).
        products: Optional list of products included in the transaction.
        totalPrice: Optional total price for the transaction.
        createdTimeStamp: Optional creation timestamp (read-only from API).
        client: Optional client that made the transaction (read-only from API).
    """

    id: Optional[int] = Field(
        default=None,
        ge=1,
        description="Unique identifier of the transaction (read-only from API).",
    )
    products: Optional[List["Product"]] = Field(
        default=None,
        description="Products included in the transaction.",
    )
    totalPrice: Optional[float] = Field(
        default=None,
        ge=0,
        description="Total transaction amount.",
    )
    createdTimeStamp: Optional[datetime] = Field(
        default=None,
        description="Transaction creation timestamp (read-only from API).",
    )
    client: Optional["Client"] = Field(
        default=None,
        description="Client associated with the transaction (read-only from API).",
    )
