"""Legacy monolithic entity definitions.

This module exists for backwards compatibility. Prefer importing models from the
individual modules (e.g., ``client_tracker.entities.client``).
"""

from .address import Address  
from .client import Client  
from .product import Product  
from .review import Review  
from .transaction import Transaction 

__all__ = ["Address", "Client", "Product", "Review", "Transaction"]
