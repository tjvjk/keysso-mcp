"""Live tests for organic and context tools against the real Keys.so API."""

from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Any
from urllib.parse import parse_qsl

import httpx
import pytest

from keysso_mcp.api import Api, ApiError
from keysso_mcp.settings import Settings
from keysso_mcp.tools import Reports


@dataclass(frozen=True)
class Case:
    """One tool test case."""

    method: str
    path: str
    query: dict[str, Any]
    group: bool = False


CASES = [
    Case(
        method="simple_ai_answers",
        path="/report/simple/organic/ai-answers",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "superwsk|desc"},
    ),
    Case(
        method="simple_concurent_pages",
        path="/report/simple/organic/concurent_pages",
        query={
            "domain": "$domain",
            "page_url": "$page_url",
            "base": "msk",
            "page": 1,
            "per_page": 1,
            "sort": "pos|asc",
        },
    ),
    Case(
        method="simple_concurents",
        path="/report/simple/organic/concurents",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "cnt|desc", "top": 10},
    ),
    Case(
        method="simple_keywords",
        path="/report/simple/organic/keywords",
        query={
            "domain": "$domain",
            "base": "msk",
            "page": 1,
            "per_page": 1,
            "sort": "pos|asc",
            "url": "/brands/adidas",
            "include_sub_levels": 1,
        },
    ),
    Case(
        method="simple_keywords_bypage",
        path="/report/simple/organic/keywords/bypage",
        query={
            "domain": "$domain",
            "page_url": "/brands/adidas",
            "base": "msk",
            "page": 1,
            "per_page": 1,
            "sort": "pos|asc",
        },
    ),
    Case(
        method="simple_lost_keywords",
        path="/report/simple/organic/lost_keywords",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "pos|asc"},
    ),
    Case(
        method="simple_lost_pages",
        path="/report/simple/organic/lost_pages",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "it50|desc"},
    ),
    Case(
        method="simple_sitepages",
        path="/report/simple/organic/sitepages",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "it50|asc"},
    ),
    Case(
        method="simple_sitepages_withkeys",
        path="/report/simple/organic/sitepages/withkeys",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "url|asc"},
    ),
    Case(
        method="group_keywords",
        path="/report/group/organic/keywords/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "wsk|desc"},
        group=True,
    ),
    Case(
        method="group_concurents",
        path="/report/group/organic/concurents/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "cnt|desc"},
        group=True,
    ),
    Case(
        method="group_sitepages",
        path="/report/group/organic/sitepages/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "vis|desc"},
        group=True,
    ),
    Case(
        method="simple_context_concurents",
        path="/report/simple/context/concurents",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "cnt|asc"},
    ),
    Case(
        method="simple_context_keywords_byads",
        path="/report/simple/context/keywords/byads",
        query={
            "domain": "$domain",
            "ads_id": "$ads_id",
            "base": "msk",
            "page": 1,
            "per_page": 1,
            "sort": "pos|asc",
        },
    ),
    Case(
        method="simple_context_keywords",
        path="/report/simple/context/keywords",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "pos|asc"},
    ),
    Case(
        method="simple_context_ads",
        path="/report/simple/context/ads",
        query={"domain": "$domain", "base": "msk", "full": True, "page": 1, "per_page": 1, "sort": "keyscnt|asc"},
    ),
    Case(
        method="simple_context_ads_links",
        path="/report/simple/context/ads/links",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "cnt|asc"},
    ),
    Case(
        method="simple_context_ads_facts",
        path="/report/simple/context/ads/facts",
        query={"domain": "$domain", "base": "msk", "page": 1, "per_page": 1, "sort": "cnt|asc"},
    ),
    Case(
        method="group_context_keywords",
        path="/report/group/context/keywords/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "weight|desc"},
        group=True,
    ),
    Case(
        method="group_context_concurents",
        path="/report/group/context/concurents/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "cnt|desc"},
        group=True,
    ),
    Case(
        method="group_context_ads",
        path="/report/group/context/ads/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "keyscnt|asc"},
        group=True,
    ),
    Case(
        method="group_context_ads_links",
        path="/report/group/context/ads/links/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "cnt|asc"},
        group=True,
    ),
    Case(
        method="group_context_ads_facts",
        path="/report/group/context/ads/facts/$rid",
        query={"rid": "$rid", "page": 1, "per_page": 1, "sort": "cnt|asc"},
        group=True,
    ),
]
SUCCESS_CASES = [item for item in CASES if item.method not in {"simple_context_ads_links", "simple_context_ads_facts"}]


def resolve(
    case: Case,
    domain: str,
    rid: str,
    page_url: str,
    ads_id: str,
) -> tuple[str, dict[str, Any], dict[str, str]]:
    """Resolve placeholders for one case."""
    query: dict[str, Any] = {}
    check: dict[str, str] = {}
    path = case.path.replace("$rid", rid)
    for name, value in case.query.items():
        item = value
        if item == "$domain":
            item = domain
        if item == "$rid":
            item = rid
        if item == "$page_url":
            item = page_url
        if item == "$ads_id":
            item = ads_id
        if name != "rid":
            text = str(item).lower() if item is True or item is False else str(item)
            check["includeSubLevels" if name == "include_sub_levels" else name] = text
        query[name] = item
    return path, query, check


def map_query(url: httpx.URL) -> dict[str, str]:
    """Convert request URL query string to a dictionary."""
    pairs = parse_qsl(url.query.decode("utf-8"), keep_blank_values=True)
    return {name: value for name, value in pairs}


@pytest.mark.live
@pytest.mark.parametrize("case", SUCCESS_CASES, ids=[item.method for item in SUCCESS_CASES])
def test_each_tool_builds_path_query_and_returns_json(
    case: Case,
    live_key: str,
    domain: str,
    rid: str,
    page_url: str,
    ads_id: str,
) -> None:
    """Each tool should send expected path/query and parse JSON response."""
    if case.group and not rid:
        pytest.skip("Group tool success checks require KEYSSO_TEST_GROUP_RID")
    target, query, check = resolve(case, domain, rid, page_url, ads_id)
    bucket: list[httpx.URL] = []

    def catch(request: httpx.Request) -> None:
        bucket.append(request.url)

    settings = Settings(KEYSSO_API_KEY=live_key)
    with httpx.Client(
        base_url=settings.base_url,
        timeout=settings.timeout,
        headers={"X-Keyso-TOKEN": settings.api_key},
        event_hooks={"request": [catch]},
    ) as client:
        payload = getattr(Reports(Api(settings, client), settings), case.method)(**query)
    result = bucket[0]
    sent = map_query(result)
    ok = (
        result.path == target
        and all(sent.get(name) == value for name, value in check.items())
        and isinstance(payload, dict)
    )
    assert ok, "Tool did not send expected request or did not parse JSON response"


@pytest.mark.live
@pytest.mark.parametrize("case", CASES, ids=[item.method for item in CASES])
def test_each_tool_builds_path_query_and_raises_api_error_on_invalid_key(
    case: Case,
    live_mode: bool,
    domain: str,
    rid: str,
    page_url: str,
    ads_id: str,
) -> None:
    """Each tool should keep request shape and raise on API auth failure."""
    group = rid or "696b62ec6bceaf00529c4dd4bce02b47"
    target, query, check = resolve(case, domain, group, page_url, ads_id)
    bucket: list[httpx.URL] = []

    def catch(request: httpx.Request) -> None:
        bucket.append(request.url)

    fake = f"invalid-{uuid.uuid4().hex}"
    settings = Settings(KEYSSO_API_KEY=fake)
    with httpx.Client(
        base_url=settings.base_url,
        timeout=settings.timeout,
        headers={"X-Keyso-TOKEN": settings.api_key},
        event_hooks={"request": [catch]},
    ) as client:
        with pytest.raises(ApiError) as state:
            getattr(Reports(Api(settings, client), settings), case.method)(**query)
    sent = map_query(bucket[0])
    status = state.value.status or 0
    ok = bucket[0].path == target and all(sent.get(name) == value for name, value in check.items()) and status >= 400
    assert ok, "Tool did not preserve request shape or did not raise API error"
