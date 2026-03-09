"""Entity model definitions for the Client Tracker API."""

from .address import Address
from .client import Client
from .input_models import (
	AddressInput,
	ClientInput,
	ProductInput,
	ProductRefInput,
	ReviewInput,
	TransactionInput,
)
from .product import Product
from .review import Review
from .transaction import Transaction

# Ensure forward references are resolved once all models are imported.
# This is required for Pydantic v2 to generate schemas for nested models.
Client.model_rebuild()
Product.model_rebuild()
Review.model_rebuild()
Transaction.model_rebuild()

__all__ = [
	"Address",
	"AddressInput",
	"Client",
	"ClientInput",
	"Product",
	"ProductInput",
	"ProductRefInput",
	"Review",
	"ReviewInput",
	"Transaction",
	"TransactionInput",
]
