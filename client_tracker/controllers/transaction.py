"""Transaction and analytics controller tools for the Client Tracker MCP server."""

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
def find_all_transactions_by_created_timestamp(
    from_date: str, to: str, pageSize: int, pageNumber: int
) -> Any:
    """Find transactions within a timestamp range."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/tansaction/find",
        params={"from": from_date, "to": to, "pageSize": pageSize, "pageNumber": pageNumber},
    )
    _raise_for_status(resp)
    return resp.json()


@mcp.tool()
def predict_revenue(years: int) -> Any:
    """Predict future revenue for a given year horizon."""

    resp = requests.get(
        f"{BASE_URL}/clienttracker/analytics/predictRevenue",
        params={"years": years},
    )
    _raise_for_status(resp)
    # Response shape is not strictly defined - return parsed JSON if possible.
    try:
        return resp.json()
    except ValueError:
        return resp.text
