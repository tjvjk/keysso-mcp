"""Organic and context endpoints exposed as MCP-ready callables."""

from __future__ import annotations

from typing import Any, final

from .api import Api
from .settings import Settings


@final
class Reports:
    """Keys.so reports mapped to typed methods."""

    def __init__(self, api: Api, settings: Settings) -> None:
        self._api = api
        self._settings = settings

    def simple_ai_answers(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/ai-answers` data."""
        return self._api.get(
            "/report/simple/organic/ai-answers",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_concurent_pages(
        self,
        *,
        domain: str,
        page_url: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/concurent_pages` data."""
        return self._api.get(
            "/report/simple/organic/concurent_pages",
            {
                "base": base,
                "domain": domain,
                "page_url": page_url,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_concurents(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
        top: int | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/concurents` data."""
        return self._api.get(
            "/report/simple/organic/concurents",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
                "top": top,
            },
        )

    def simple_keywords(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
        url: str | None = None,
        include_sub_levels: int | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/keywords` data."""
        return self._api.get(
            "/report/simple/organic/keywords",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
                "url": url,
                "includeSubLevels": include_sub_levels,
            },
        )

    def simple_keywords_bypage(
        self,
        *,
        domain: str,
        page_url: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/keywords/bypage` data."""
        return self._api.get(
            "/report/simple/organic/keywords/bypage",
            {
                "base": base,
                "domain": domain,
                "page_url": page_url,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_lost_keywords(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/lost_keywords` data."""
        return self._api.get(
            "/report/simple/organic/lost_keywords",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_lost_pages(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/lost_pages` data."""
        return self._api.get(
            "/report/simple/organic/lost_pages",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_sitepages(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/sitepages` data."""
        return self._api.get(
            "/report/simple/organic/sitepages",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_sitepages_withkeys(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/organic/sitepages/withkeys` data."""
        return self._api.get(
            "/report/simple/organic/sitepages/withkeys",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_keywords(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/organic/keywords/{rid}` data."""
        return self._api.get(
            f"/report/group/organic/keywords/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_concurents(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/organic/concurents/{rid}` data."""
        return self._api.get(
            f"/report/group/organic/concurents/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_sitepages(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/organic/sitepages/{rid}` data."""
        return self._api.get(
            f"/report/group/organic/sitepages/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_context_concurents(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/context/concurents` data."""
        return self._api.get(
            "/report/simple/context/concurents",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_context_keywords_byads(
        self,
        *,
        domain: str,
        ads_id: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/context/keywords/byads` data."""
        return self._api.get(
            "/report/simple/context/keywords/byads",
            {
                "base": base,
                "domain": domain,
                "ads_id": ads_id,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_context_keywords(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/context/keywords` data."""
        return self._api.get(
            "/report/simple/context/keywords",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_context_ads(
        self,
        *,
        domain: str,
        base: str | None = None,
        full: bool | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/context/ads` data."""
        return self._api.get(
            "/report/simple/context/ads",
            {
                "base": base,
                "domain": domain,
                "full": full,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_context_ads_links(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/context/ads/links` data."""
        return self._api.get(
            "/report/simple/context/ads/links",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def simple_context_ads_facts(
        self,
        *,
        domain: str,
        base: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/simple/context/ads/facts` data."""
        return self._api.get(
            "/report/simple/context/ads/facts",
            {
                "base": base,
                "domain": domain,
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_context_keywords(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/context/keywords/{rid}` data."""
        return self._api.get(
            f"/report/group/context/keywords/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_context_concurents(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/context/concurents/{rid}` data."""
        return self._api.get(
            f"/report/group/context/concurents/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_context_ads(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/context/ads/{rid}` data."""
        return self._api.get(
            f"/report/group/context/ads/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_context_ads_links(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/context/ads/links/{rid}` data."""
        return self._api.get(
            f"/report/group/context/ads/links/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )

    def group_context_ads_facts(
        self,
        *,
        rid: str,
        page: int | None = None,
        per_page: int | None = None,
        sort: str | None = None,
        filter: str | None = None,
    ) -> dict[str, Any]:
        """Get `/report/group/context/ads/facts/{rid}` data."""
        return self._api.get(
            f"/report/group/context/ads/facts/{rid}",
            {
                "page": page or self._settings.default_page,
                "per_page": per_page or self._settings.default_per_page,
                "sort": sort,
                "filter": filter,
            },
        )
