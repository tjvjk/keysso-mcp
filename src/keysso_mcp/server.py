"""FastMCP server exposing Keys.so organic report tools."""

from __future__ import annotations

import os
from typing import Any, cast

from fastmcp import FastMCP

from keysso_mcp.api import Api
from keysso_mcp.settings import Settings
from keysso_mcp.tools import Organic


def create_server(organic: Organic | None = None) -> FastMCP:
    """Create a configured FastMCP server instance."""
    if organic is None:
        settings = Settings()
        instance = Organic(Api(settings), settings)
    else:
        instance = organic
    mcp = FastMCP("keysso-organic")

    @mcp.tool(
        name="report_simple_organic_ai_answers",
        description=(
            "Получить `/report/simple/organic/ai-answers`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Запросы, где домен упоминается в ИИ-ответах\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `403 application/json`: Доступ запрещен\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/concurent_pages`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Конкурирующие страницы в органической выдаче для целевой страницы\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/concurents`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Конкурирующие домены в органической выдаче\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/keywords`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Органические ключевые слова для домена\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Органические ключевые слова для домена",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
            },
            "required": ["current_page", "per_page", "last_page", "total", "data"],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/keywords/bypage`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Органические ключевые слова для выбранной страницы\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Органические ключевые слова для выбранной страницы",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
            },
            "required": ["current_page", "per_page", "last_page", "total", "data"],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/lost_keywords`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Потерянные органические ключевые слова для домена\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Потерянные органические ключевые слова для домена",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
            },
            "required": ["current_page", "per_page", "last_page", "total", "data"],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/lost_pages`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Потерянные органические страницы для домена\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Потерянные органические страницы для домена",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
            },
            "required": ["current_page", "per_page", "last_page", "total", "data"],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/sitepages`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Органические страницы домена\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/simple/organic/sitepages/withkeys`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Органические запросы сайта, сгруппированные по страницам\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `400 application/json`: Некорректные параметры запроса или их формат\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/group/organic/keywords/{rid}`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Органические ключевые слова для группы отчета\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/group/organic/concurents/{rid}`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Конкурирующие домены для группы отчета\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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
        description=(
            "Получить `/report/group/organic/sitepages/{rid}`.\n\n"
            "Форматы ответов:\n"
            "- `200 application/json`: Органические страницы для группы отчета\n"
            "- `202 application/json`: Запрос принят, отчет еще строится\n"
            "- `401 application/json`: Ошибка авторизации\n"
            "- `404 application/json`: Запрошенный ресурс не найден\n"
            "- `429 application/json`: Превышен лимит запросов для текущего тарифа\n"
            "- `500 application/json`: Внутренняя ошибка на стороне Keys.so"
        ),
        output_schema={
            "type": "object",
            "description": "Успешный ответ отчета или ответ о построении отчета",
            "properties": {
                "current_page": {"type": "integer", "description": "Номер текущей страницы"},
                "per_page": {"type": "integer", "description": "Количество записей на странице"},
                "last_page": {"type": "integer", "description": "Номер последней доступной страницы"},
                "total": {"type": "integer", "description": "Общее количество записей"},
                "data": {
                    "type": "array",
                    "description": "Строки отчета",
                    "items": {"type": "object", "additionalProperties": True},
                },
                "error": {"type": "string", "description": "Детали состояния построения"},
                "retry_after": {
                    "type": "integer",
                    "description": "Рекомендуемый интервал повтора в секундах",
                },
            },
            "anyOf": [
                {"required": ["current_page", "per_page", "last_page", "total", "data"]},
                {"required": ["error"]},
            ],
            "additionalProperties": True,
        },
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

    return mcp


def main() -> None:
    """Run the MCP server with stdio transport."""
    create_server().run(transport="stdio")


mcp = create_server() if os.getenv("KEYSSO_API_KEY") else create_server(cast(Organic, object()))
