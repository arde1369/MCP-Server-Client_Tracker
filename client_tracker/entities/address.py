"""Address entity model."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field


class Address(BaseModel):
    """A postal address for a client.

    Attributes:
        id: Optional identifier for the address record.
        aptOrSte: Optional apartment or suite number.
        city: Optional city name.
        state: Optional state/region.
        zip: Optional postal code.
        country: Optional country name.
        street: Optional street address.
    """

    id: Optional[int] = Field(
        default=None,
        ge=1,
        description="Unique identifier of the address record.",
    )
    aptOrSte: Optional[str] = Field(
        default=None,
        description="Apartment or suite value, if applicable.",
    )
    city: Optional[str] = Field(default=None, description="City name.")
    state: Optional[str] = Field(default=None, description="State or province name.")
    zip: Optional[str] = Field(default=None, description="Postal or ZIP code.")
    country: Optional[str] = Field(default=None, description="Country name.")
    street: Optional[str] = Field(default=None, description="Street address line.")
