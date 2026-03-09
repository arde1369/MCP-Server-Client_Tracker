"""Non-recursive input models used by MCP tool parameters.

These models keep tool schemas compact for MCP clients while preserving
validation for write operations.
"""

from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field


class AddressInput(BaseModel):
    """Input payload for an address."""

    aptOrSte: Optional[str] = Field(default=None, description="Apartment or suite.")
    city: Optional[str] = Field(default=None, description="City name.")
    state: Optional[str] = Field(default=None, description="State or province.")
    zip: Optional[str] = Field(default=None, description="Postal code.")
    country: Optional[str] = Field(default=None, description="Country name.")
    street: Optional[str] = Field(default=None, description="Street address.")


class ClientInput(BaseModel):
    """Input payload for creating a client."""

    firstname: str = Field(..., min_length=1, description="Client first name.")
    lastname: str = Field(..., min_length=1, description="Client last name.")
    address: Optional[AddressInput] = Field(
        default=None, description="Client address details."
    )
    rating: Optional[int] = Field(default=None, ge=0, description="Initial rating.")
    numberOfRatings: Optional[int] = Field(
        default=None,
        ge=0,
        description="Initial number of ratings.",
    )


class ProductInput(BaseModel):
    """Input payload for creating a product."""

    price: Optional[float] = Field(default=None, ge=0, description="Product price.")
    name: str = Field(..., min_length=1, description="Product name.")
    description: Optional[str] = Field(default=None, description="Product description.")
    active: Optional[bool] = Field(
        default=None,
        description="Whether the product should be active.",
    )


class ProductRefInput(BaseModel):
    """Minimal product reference for nested request payloads."""

    id: int = Field(..., ge=1, description="Product ID.")


class ReviewInput(BaseModel):
    """Input payload for creating a product review."""

    rating: int = Field(..., ge=0, description="Review rating value.")
    description: Optional[str] = Field(default=None, description="Review comment.")
    product: ProductRefInput = Field(..., description="Referenced product.")


class TransactionInput(BaseModel):
    """Input payload for creating a transaction."""

    products: List[ProductRefInput] = Field(
        default_factory=list,
        description="Products included in the transaction.",
    )
    totalPrice: Optional[float] = Field(
        default=None,
        ge=0,
        description="Total transaction price.",
    )
