"""FastMCP server exposing Keys.so organic and context report tools."""

from __future__ import annotations

import os
from typing import Any, cast

from fastmcp import FastMCP

from keysso_mcp.api import Api
from keysso_mcp.settings import Settings
from keysso_mcp.tools import Reports

_PAGE_PROPERTIES = {
    "current_page": {"type": "integer", "description": "Номер текущей страницы"},
    "per_page": {"type": "integer", "description": "Количество записей на странице"},
    "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
    "total": {"type": "integer", "description": "Общее количество записей"},
    "data": {
        "type": "array",
        "description": "Строки отчета",
        "items": {"type": "object", "additionalProperties": True},
    },
}
_PAGE_REQUIRED = ["current_page", "per_page", "last_page", "total", "data"]
_PAGED_OUTPUT_SCHEMA = {
    "type": "object",
    "description": "Успешный ответ отчета",
    "properties": _PAGE_PROPERTIES,
    "required": _PAGE_REQUIRED,
    "additionalProperties": True,
}
_ACCEPTED_OUTPUT_SCHEMA = {
    "type": "object",
    "description": "Успешный ответ отчета или ответ о построении отчета",
    "properties": _PAGE_PROPERTIES | {
        "error": {"type": "string", "description": "Детали состояния построения"},
        "retry_after": {
            "type": "integer",
            "description": "Рекомендуемый интервал повтора в секундах",
        },
    },
    "anyOf": [
        {"required": _PAGE_REQUIRED},
        {"required": ["error"]},
    ],
    "additionalProperties": True,
}
_RESPONSE_TEXT = {
    "202": "Запрос принят, отчет еще строится",
    "400": "Некорректные параметры запроса или их формат",
    "401": "Ошибка авторизации",
    "403": "Доступ запрещен",
    "404": "Запрошенный ресурс не найден",
    "429": "Превышен лимит запросов для текущего тарифа",
    "500": "Внутренняя ошибка на стороне Keys.so",
}
_PENDING_CODES = ("202", "401", "404", "429", "500")
_PENDING_BAD_REQUEST_CODES = ("202", "400", "401", "404", "429", "500")
_PENDING_BAD_REQUEST_FORBIDDEN_CODES = ("202", "400", "401", "403", "404", "429", "500")
_READY_BAD_REQUEST_CODES = ("400", "401", "404", "429", "500")


def _description(path: str, success: str, codes: tuple[str, ...]) -> str:
    """Build an MCP tool description with documented response formats."""
    lines = [f"Получить `{path}`.", "", "Форматы ответов:", f"- `200 application/json`: {success}"]
    lines.extend(f"- `{code} application/json`: {_RESPONSE_TEXT[code]}" for code in codes)
    return "\n".join(lines)


def create_server(reports: Reports | None = None) -> FastMCP:
    """Create a configured FastMCP server instance."""
    if reports is None:
        settings = Settings()
        instance = Reports(Api(settings), settings)
    else:
        instance = reports
    mcp = FastMCP("keysso")

    @mcp.tool(
        name="report_simple_organic_ai_answers",
        description=_description(
            "/report/simple/organic/ai-answers",
            "Запросы, где домен упоминается в ИИ-ответах",
            _PENDING_BAD_REQUEST_FORBIDDEN_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_ai_answers(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/ai-answers`."""
        return instance.simple_ai_answers(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_organic_concurent_pages",
        description=_description(
            "/report/simple/organic/concurent_pages",
            "Конкурирующие страницы в органической выдаче для целевой страницы",
            _PENDING_BAD_REQUEST_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_concurent_pages(
        domain: str,
        page_url: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/concurent_pages`."""
        return instance.simple_concurent_pages(
            domain=domain,
            page_url=page_url,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_organic_concurents",
        description=_description(
            "/report/simple/organic/concurents",
            "Конкурирующие домены в органической выдаче",
            _PENDING_BAD_REQUEST_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_concurents(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
        top: int | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/concurents`."""
        return instance.simple_concurents(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
            top=top,
        )

    @mcp.tool(
        name="report_simple_organic_keywords",
        description=_description(
            "/report/simple/organic/keywords",
            "Органические ключевые слова для домена",
            _READY_BAD_REQUEST_CODES,
        ),
        output_schema=_PAGED_OUTPUT_SCHEMA,
    )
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
        """Получить `/report/simple/organic/keywords`."""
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

    @mcp.tool(
        name="report_simple_organic_keywords_bypage",
        description=_description(
            "/report/simple/organic/keywords/bypage",
            "Органические ключевые слова для выбранной страницы",
            _READY_BAD_REQUEST_CODES,
        ),
        output_schema=_PAGED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_keywords_bypage(
        domain: str,
        page_url: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/keywords/bypage`."""
        return instance.simple_keywords_bypage(
            domain=domain,
            page_url=page_url,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_organic_lost_keywords",
        description=_description(
            "/report/simple/organic/lost_keywords",
            "Потерянные органические ключевые слова для домена",
            _READY_BAD_REQUEST_CODES,
        ),
        output_schema=_PAGED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_lost_keywords(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/lost_keywords`."""
        return instance.simple_lost_keywords(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_organic_lost_pages",
        description=_description(
            "/report/simple/organic/lost_pages",
            "Потерянные органические страницы для домена",
            _READY_BAD_REQUEST_CODES,
        ),
        output_schema=_PAGED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_lost_pages(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/lost_pages`."""
        return instance.simple_lost_pages(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_organic_sitepages",
        description=_description(
            "/report/simple/organic/sitepages",
            "Органические страницы домена",
            _PENDING_BAD_REQUEST_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_sitepages(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/sitepages`."""
        return instance.simple_sitepages(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_organic_sitepages_withkeys",
        description=_description(
            "/report/simple/organic/sitepages/withkeys",
            "Органические запросы сайта, сгруппированные по страницам",
            _PENDING_BAD_REQUEST_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_organic_sitepages_withkeys(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/organic/sitepages/withkeys`."""
        return instance.simple_sitepages_withkeys(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_organic_keywords",
        description=_description(
            "/report/group/organic/keywords/{rid}",
            "Органические ключевые слова для группы отчета",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_organic_keywords(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/organic/keywords/{rid}`."""
        return instance.group_keywords(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_organic_concurents",
        description=_description(
            "/report/group/organic/concurents/{rid}",
            "Конкурирующие домены для группы отчета",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_organic_concurents(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/organic/concurents/{rid}`."""
        return instance.group_concurents(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_organic_sitepages",
        description=_description(
            "/report/group/organic/sitepages/{rid}",
            "Органические страницы для группы отчета",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_organic_sitepages(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/organic/sitepages/{rid}`."""
        return instance.group_sitepages(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_context_concurents",
        description=_description(
            "/report/simple/context/concurents",
            "Контекстная реклама - конкуренты",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_context_concurents(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/context/concurents`."""
        return instance.simple_context_concurents(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_context_keywords_byads",
        description=_description(
            "/report/simple/context/keywords/byads",
            "Ключевые слова по объявлению",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_context_keywords_byads(
        domain: str,
        ads_id: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/context/keywords/byads`."""
        return instance.simple_context_keywords_byads(
            domain=domain,
            ads_id=ads_id,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_context_keywords",
        description=_description(
            "/report/simple/context/keywords",
            "Контекстная реклама - ключевые слова",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_context_keywords(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/context/keywords`."""
        return instance.simple_context_keywords(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_context_ads",
        description=_description(
            "/report/simple/context/ads",
            "Контекстная реклама - объявления",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_context_ads(
        domain: str,
        base: str | None = None,
        full: bool | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/context/ads`."""
        return instance.simple_context_ads(
            domain=domain,
            base=base,
            full=full,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_context_ads_links",
        description=_description(
            "/report/simple/context/ads/links",
            "Контекстная реклама - объявления, уникальные ссылки",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_context_ads_links(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/context/ads/links`."""
        return instance.simple_context_ads_links(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_simple_context_ads_facts",
        description=_description(
            "/report/simple/context/ads/facts",
            "Контекстная реклама - объявления, уникальные факты",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_simple_context_ads_facts(
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/simple/context/ads/facts`."""
        return instance.simple_context_ads_facts(
            domain=domain,
            base=base,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_context_keywords",
        description=_description(
            "/report/group/context/keywords/{rid}",
            "Ключевые слова группы",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_context_keywords(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/context/keywords/{rid}`."""
        return instance.group_context_keywords(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_context_concurents",
        description=_description(
            "/report/group/context/concurents/{rid}",
            "Конкуренты группы",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_context_concurents(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/context/concurents/{rid}`."""
        return instance.group_context_concurents(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_context_ads",
        description=_description(
            "/report/group/context/ads/{rid}",
            "Объявления группы",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_context_ads(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/context/ads/{rid}`."""
        return instance.group_context_ads(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_context_ads_links",
        description=_description(
            "/report/group/context/ads/links/{rid}",
            "Объявления, уникальные ссылки группы",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_context_ads_links(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/context/ads/links/{rid}`."""
        return instance.group_context_ads_links(
            rid=rid,
            page=page,
            per_page=per_page,
            sort=sort,
            filter=filter,
        )

    @mcp.tool(
        name="report_group_context_ads_facts",
        description=_description(
            "/report/group/context/ads/facts/{rid}",
            "Объявления, уникальные факты группы",
            _PENDING_CODES,
        ),
        output_schema=_ACCEPTED_OUTPUT_SCHEMA,
    )
    def report_group_context_ads_facts(
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Получить `/report/group/context/ads/facts/{rid}`."""
        return instance.group_context_ads_facts(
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


mcp = create_server() if os.getenv("KEYSSO_API_KEY") else create_server(cast(Reports, object()))
