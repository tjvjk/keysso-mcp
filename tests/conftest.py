"""Shared fixtures for live test execution."""

from __future__ import annotations

import os
from typing import Any

import httpx
import pytest
from pydantic import ValidationError

from keysso_mcp.settings import Settings


def fetch(live_key: str, path: str, query: dict[str, Any]) -> dict[str, Any]:
    """Fetch one live JSON payload for discovery fixtures."""
    settings = Settings(KEYSSO_API_KEY=live_key)
    with httpx.Client(
        base_url=settings.base_url,
        timeout=settings.timeout,
        headers={"X-Keyso-TOKEN": settings.api_key},
    ) as client:
        response = client.get(path, params=query)
    if response.status_code >= 400:
        pytest.skip(f"Live discovery failed for {path} with status {response.status_code}")
    try:
        payload = response.json()
    except ValueError:
        pytest.skip(f"Live discovery returned non-JSON payload for {path}")
    if isinstance(payload, dict):
        return payload
    pytest.skip(f"Live discovery returned non-object JSON for {path}")


@pytest.fixture(scope="session")
def live_mode() -> bool:
    """Enable live tests only when explicitly requested."""
    if os.getenv("KEYSSO_RUN_LIVE_TESTS") != "1":
        pytest.skip("Live tests are disabled without KEYSSO_RUN_LIVE_TESTS=1")
    return True


@pytest.fixture(scope="session")
def live_key(live_mode: bool) -> str:
    """Provide API key for live tests."""
    try:
        value = Settings().api_key.strip()
    except ValidationError:
        value = ""
    if not value:
        pytest.skip("Live tests require KEYSSO_API_KEY")
    return value


@pytest.fixture(scope="session")
def domain() -> str:
    """Provide test domain."""
    value = os.getenv("KEYSSO_TEST_DOMAIN", "wildberries.ru").strip()
    if not value:
        pytest.skip("Live tests require KEYSSO_TEST_DOMAIN")
    return value


@pytest.fixture(scope="session")
def rid() -> str:
    """Provide group report id when available."""
    return os.getenv("KEYSSO_TEST_GROUP_RID", "").strip()


@pytest.fixture(scope="session")
def page_url(live_key: str, domain: str) -> str:
    """Provide a page url that returns JSON for concurent pages tests."""
    settings = Settings(KEYSSO_API_KEY=live_key)
    with httpx.Client(
        base_url=settings.base_url,
        timeout=settings.timeout,
        headers={"X-Keyso-TOKEN": settings.api_key},
    ) as client:
        response = client.get(
            "/report/simple/organic/sitepages",
            params={"base": "msk", "domain": domain, "page": 1, "per_page": 5, "sort": "it50|asc"},
        )
        payload = response.json() if response.status_code < 400 else {}
        data = payload.get("data") or []
        for item in data:
            value = str(item.get("url", "")).strip()
            if not value:
                continue
            probe = client.get(
                "/report/simple/organic/concurent_pages",
                params={
                    "base": "msk",
                    "domain": domain,
                    "page_url": value,
                    "page": 1,
                    "per_page": 1,
                    "sort": "pos|asc",
                },
            )
            kind = probe.headers.get("content-type", "")
            if "application/json" in kind:
                return value
    pytest.skip("Live discovery found no organic page url with JSON concurent pages response")


@pytest.fixture(scope="session")
def ads_id(live_key: str, domain: str) -> str:
    """Provide a real ads id for context by-ads tests."""
    payload = fetch(
        live_key,
        "/report/simple/context/ads",
        {"base": "msk", "domain": domain, "page": 1, "per_page": 1, "sort": "keyscnt|asc"},
    )
    data = payload.get("data") or []
    if not data:
        pytest.skip("Live discovery returned no context ads")
    value = str(data[0].get("id", "")).strip()
    if not value:
        pytest.skip("Live discovery returned empty context ads id")
    return value
