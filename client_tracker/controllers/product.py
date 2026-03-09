"""Product controller tools for the Client Tracker MCP server."""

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
def add_product(product: dict[str, Any]) -> Any:
    """Create a new product record."""

    resp = requests.post(f"{BASE_URL}/clienttracker/product", json=product)
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def deactivate_product_by_name(name: str) -> Any:
    """Deactivate a product by name."""

    resp = requests.put(
        f"{BASE_URL}/clienttracker/product/deactivate/name", params={"name": name}
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def deactivate_product_by_id(id: int) -> Any:
    """Deactivate a product by ID."""

    resp = requests.put(
        f"{BASE_URL}/clienttracker/product/deactivate/id", params={"id": id}
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def activate_product_by_name(name: str) -> Any:
    """Activate a product by name."""

    resp = requests.put(
        f"{BASE_URL}/clienttracker/product/activate/name", params={"name": name}
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def activate_product_by_id(id: int) -> Any:
    """Activate a product by ID."""

    resp = requests.put(
        f"{BASE_URL}/clienttracker/product/activate/id", params={"id": id}
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def find_product_by_name(name: str) -> Any:
    """Find a product by name."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/product/name", params={"name": name}
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def find_product_by_id(id: int) -> Any:
    """Find a product by ID."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/product/id", params={"id": id}
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def retrieve_all_reviews_for_product_by_id(
    id: int, pageNumber: int, pageSize: int
) -> Any:
    """Retrieve a page of reviews for a product."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/product/reviews/id",
        params={"id": id, "pageNumber": pageNumber, "pageSize": pageSize},
    )
    _raise_for_status(resp)
    return resp.json()
