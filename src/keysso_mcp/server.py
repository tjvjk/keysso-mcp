"""FastMCP server exposing Keys.so organic report tools."""

from __future__ import annotations

from typing import Any

from fastmcp import FastMCP

from .api import Api
from .settings import Settings
from .tools import Organic


def create_server(organic: Organic | None = None) -> FastMCP:
    """Create a configured FastMCP server instance."""
    if organic is None:
        settings = Settings()
        instance = Organic(Api(settings), settings)
    else:
        instance = organic
    mcp = FastMCP("keysso-organic")

    @mcp.tool(name="report_simple_organic_ai_answers")
    def report_simple_organic_ai_answers(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/ai-answers`."""
        return instance.simple_ai_answers(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_simple_organic_concurent_pages")
    def report_simple_organic_concurent_pages(
        domain: str,
        page_url: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/concurent_pages`."""
        return instance.simple_concurent_pages(
            domain=domain,
            page_url=page_url,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_simple_organic_concurents")
    def report_simple_organic_concurents(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
        top: int | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/concurents`."""
        return instance.simple_concurents(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
            top=top,
        )

    @mcp.tool(name="report_simple_organic_keywords")
    def report_simple_organic_keywords(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
        url: str | None = None,
        include_sub_levels: int | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/keywords`."""
        return instance.simple_keywords(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
            url=url,
            include_sub_levels=include_sub_levels,
        )

    @mcp.tool(name="report_simple_organic_keywords_bypage")
    def report_simple_organic_keywords_bypage(
        domain: str,
        page_url: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/keywords/bypage`."""
        return instance.simple_keywords_bypage(
            domain=domain,
            page_url=page_url,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_simple_organic_lost_keywords")
    def report_simple_organic_lost_keywords(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/lost_keywords`."""
        return instance.simple_lost_keywords(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_simple_organic_lost_pages")
    def report_simple_organic_lost_pages(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/lost_pages`."""
        return instance.simple_lost_pages(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_simple_organic_sitepages")
    def report_simple_organic_sitepages(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/sitepages`."""
        return instance.simple_sitepages(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_simple_organic_sitepages_withkeys")
    def report_simple_organic_sitepages_withkeys(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/sitepages/withkeys`."""
        return instance.simple_sitepages_withkeys(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_group_organic_keywords")
    def report_group_organic_keywords(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/organic/keywords/{rid}`."""
        return instance.group_keywords(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_group_organic_concurents")
    def report_group_organic_concurents(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/organic/concurents/{rid}`."""
        return instance.group_concurents(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(name="report_group_organic_sitepages")
    def report_group_organic_sitepages(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/organic/sitepages/{rid}`."""
        return instance.group_sitepages(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    return mcp


def main() -> None:
    """Run the MCP server with stdio transport."""
    create_server().run(transport="stdio")
