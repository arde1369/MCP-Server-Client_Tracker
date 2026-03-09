"""Client entity model."""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class Client(BaseModel):
    """A customer record.

    Attributes:
        id: Optional id of the client.
        firstname: Client first name.
        lastname: Client last name.
        address: Optional address of the client.
        rating: Optional average rating for the client.
        numberOfRatings: Optional number of times the client was rated.
        createdTimeStamp: Optional created datetime in ISO format (read-only from API).
        reviews: Optional list of reviews added by the client (read-only).
        transactions: Optional list of transactions made by the client (read-only).
    """

    id: Optional[int] = Field(
        default=None,
        ge=1,
        description="Unique identifier of the client.",
    )
    firstname: str = Field(
        ...,
        min_length=1,
        description="Client first name.",
    )
    lastname: str = Field(
        ...,
        min_length=1,
        description="Client last name.",
    )
    address: Optional["Address"] = Field(
        default=None,
        description="Address information associated with the client.",
    )
    rating: Optional[int] = Field(
        default=None,
        ge=0,
        description="Current aggregated client rating.",
    )
    numberOfRatings: Optional[int] = Field(
        default=None,
        ge=0,
        description="How many ratings have been applied to this client.",
    )
    createdTimeStamp: Optional[datetime] = Field(
        default=None,
        description="Client record creation timestamp (read-only from API).",
    )
    reviews: Optional[List["Review"]] = Field(
        default=None,
        description="Reviews created by this client (read-only from API).",
    )
    transactions: Optional[List["Transaction"]] = Field(
        default=None,
        description="Transactions associated with this client (read-only from API).",
    )
