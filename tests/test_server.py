"""Server metadata tests."""

from __future__ import annotations

import asyncio
from typing import cast

from keysso_mcp.server import create_server
from keysso_mcp.tools import Reports


def test_server_uses_expected_name() -> None:
    """Server should expose the requested MCP name."""
    server = create_server(cast(Reports, object()))
    assert server.name == "keysso", "Server still exposes the wrong MCP name"


def test_each_tool_includes_documented_response_codes_in_description() -> None:
    """Every tool description should list all response formats."""
    tools = asyncio.run(create_server(cast(Reports, object())).list_tools())
    names = {item.name: item.description or "" for item in tools}
    expected = {
        "report_simple_organic_ai_answers": ("200", "202", "400", "401", "403", "404", "429", "500"),
        "report_simple_organic_concurent_pages": ("200", "202", "400", "401", "404", "429", "500"),
        "report_simple_organic_concurents": ("200", "202", "400", "401", "404", "429", "500"),
        "report_simple_organic_keywords": ("200", "400", "401", "404", "429", "500"),
        "report_simple_organic_keywords_bypage": ("200", "400", "401", "404", "429", "500"),
        "report_simple_organic_lost_keywords": ("200", "400", "401", "404", "429", "500"),
        "report_simple_organic_lost_pages": ("200", "400", "401", "404", "429", "500"),
        "report_simple_organic_sitepages": ("200", "202", "400", "401", "404", "429", "500"),
        "report_simple_organic_sitepages_withkeys": ("200", "202", "400", "401", "404", "429", "500"),
        "report_group_organic_keywords": ("200", "202", "401", "404", "429", "500"),
        "report_group_organic_concurents": ("200", "202", "401", "404", "429", "500"),
        "report_group_organic_sitepages": ("200", "202", "401", "404", "429", "500"),
        "report_simple_context_concurents": ("200", "202", "401", "404", "429", "500"),
        "report_simple_context_keywords_byads": ("200", "202", "401", "404", "429", "500"),
        "report_simple_context_keywords": ("200", "202", "401", "404", "429", "500"),
        "report_simple_context_ads": ("200", "202", "401", "404", "429", "500"),
        "report_simple_context_ads_links": ("200", "202", "401", "404", "429", "500"),
        "report_simple_context_ads_facts": ("200", "202", "401", "404", "429", "500"),
        "report_group_context_keywords": ("200", "202", "401", "404", "429", "500"),
        "report_group_context_concurents": ("200", "202", "401", "404", "429", "500"),
        "report_group_context_ads": ("200", "202", "401", "404", "429", "500"),
        "report_group_context_ads_links": ("200", "202", "401", "404", "429", "500"),
        "report_group_context_ads_facts": ("200", "202", "401", "404", "429", "500"),
    }
    ok = all(
        all(f"`{code} application/json`" in names.get(name, "") for code in codes) for name, codes in expected.items()
    )
    assert ok, "Tool descriptions do not include all documented response formats"


def test_each_tool_output_schema_covers_every_success_shape() -> None:
    """Every tool output schema should include all successful payload shapes."""
    tools = asyncio.run(create_server(cast(Reports, object())).list_tools())
    names = {item.name: item.output_schema for item in tools}
    accepted = {
        "report_simple_organic_ai_answers",
        "report_simple_organic_concurent_pages",
        "report_simple_organic_concurents",
        "report_simple_organic_sitepages",
        "report_simple_organic_sitepages_withkeys",
        "report_group_organic_keywords",
        "report_group_organic_concurents",
        "report_group_organic_sitepages",
        "report_simple_context_concurents",
        "report_simple_context_keywords_byads",
        "report_simple_context_keywords",
        "report_simple_context_ads",
        "report_simple_context_ads_links",
        "report_simple_context_ads_facts",
        "report_group_context_keywords",
        "report_group_context_concurents",
        "report_group_context_ads",
        "report_group_context_ads_links",
        "report_group_context_ads_facts",
    }
    single = {
        "report_simple_organic_keywords",
        "report_simple_organic_keywords_bypage",
        "report_simple_organic_lost_keywords",
        "report_simple_organic_lost_pages",
    }
    ok = (
        all("anyOf" in names.get(name, {}) and len(names.get(name, {}).get("anyOf", [])) == 2 for name in accepted)
        and all("anyOf" not in names.get(name, {}) for name in single)
        and all("data" in names.get(name, {}).get("properties", {}) for name in single)
    )
    assert ok, "Tool output schemas do not describe all successful response shapes"
