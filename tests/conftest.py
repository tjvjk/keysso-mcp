"""Shared fixtures for live test execution."""

from __future__ import annotations

import os

import pytest
from pydantic import ValidationError

from keysso_mcp.settings import Settings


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
