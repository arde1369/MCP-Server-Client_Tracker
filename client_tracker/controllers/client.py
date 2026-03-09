"""Client controller tools for the Client Tracker MCP server."""

from __future__ import annotations

import os
from typing import Any

import requests

from ..server import mcp

BASE_URL = os.getenv("CLIENT_TRACKER_BASE_URL", "http://host.docker.internal:8080")


def _raise_for_status(resp: requests.Response) -> None:
    try:
        resp.raise_for_status()
    except requests.HTTPError as exc:
        raise RuntimeError(f"Request failed ({resp.status_code}): {resp.text}") from exc


@mcp.tool()
def add_client(client: dict[str, Any]) -> Any:
    """Create a new client record."""

    resp = requests.post(f"{BASE_URL}/clienttracker/client", json=client)
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def update_rating_for_client_by_firstname_and_lastname(
    firstname: str, lastname: str, rating: int
) -> str:
    """Update a client's rating by first and last name."""

    resp = requests.put(
        f"{BASE_URL}/clienttracker/client/rating/name",
        params={"firstname": firstname, "lastname": lastname, "rating": rating},
    )
    _raise_for_status(resp)
    return resp.text


@mcp.tool()
def update_rating_for_client_by_id(id: int, rating: int) -> str:
    """Update a client's rating by client ID."""

    resp = requests.put(
        f"{BASE_URL}/clienttracker/client/rating/id",
        params={"id": id, "rating": rating},
    )
    _raise_for_status(resp)
    return resp.text


@mcp.tool()
def retrieve_client_by_firstname_and_lastname(
    firstname: str, lastname: str
) -> Any:
    """Retrieve a client by first and last name."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/client/name",
        params={"firstname": firstname, "lastname": lastname},
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def retrieve_client_by_id(id: int) -> Any:
    """Retrieve a client by client ID."""

    resp = requests.get(f"{BASE_URL}/clienttracker/client/id", params={"id": id})
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def add_transaction_for_client_by_id(
    clientId: int, transaction: dict[str, Any]
) -> str:
    """Add a transaction for a client."""

    resp = requests.post(
        f"{BASE_URL}/clienttracker/client/transactions",
        params={"clientId": clientId},
        json=transaction,
    )
    _raise_for_status(resp)
    return resp.text


@mcp.tool()
def add_review_for_product_by_client_id(
    clientId: int, review: dict[str, Any]
) -> str:
    """Add a product review for a client."""

    resp = requests.post(
        f"{BASE_URL}/clienttracker/client/reviews",
        params={"clientId": clientId},
        json=review,
    )
    _raise_for_status(resp)
    return resp.text


@mcp.tool()
def get_transactions_by_client_by_id(
    id: int, pageNumber: int, pageSize: int
) -> Any:
    """Get a page of transactions for a client."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/client/transactions/id",
        params={"id": id, "pageNumber": pageNumber, "pageSize": pageSize},
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def get_reviews_added_by_client_by_id(
    id: int, pageNumber: int, pageSize: int
) -> Any:
    """Get a page of reviews submitted by a client."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/client/reviews/id",
        params={"id": id, "pageNumber": pageNumber, "pageSize": pageSize},
    )
    _raise_for_status(resp)
    return resp.json()
