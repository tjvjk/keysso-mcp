"""HTTP access layer for Keys.so endpoints."""

from __future__ import annotations

from typing import Any, final

import httpx

from .settings import Settings


@final
class ApiError(RuntimeError):
    """API request failure with request context."""

    def __init__(self, message: str, *, path: str, query: dict[str, Any], status: int | None) -> None:
        super().__init__(message)
        self.path = path
        self.query = query
        self.status = status


@final
class Api:
    """Client for calling Keys.so API endpoints."""

    def __init__(self, settings: Settings, client: httpx.Client | None = None) -> None:
        self._settings = settings
        self._owns = client is None
        self._client = client or httpx.Client(
            base_url=settings.base_url,
            timeout=settings.timeout,
            headers={"X-Keyso-TOKEN": settings.api_key},
        )

    def close(self) -> bool:
        """Close managed HTTP resources and report close status."""
        if self._owns:
            self._client.close()
            return True
        return False

    def get(self, path: str, query: dict[str, Any]) -> dict[str, Any]:
        """Call one GET endpoint and parse its JSON payload."""
        clean = {name: value for name, value in query.items() if value is not None}
        try:
            response = self._client.get(path, params=clean)
        except httpx.HTTPError as err:
            detail = f"Request failed for path={path} query={clean}: {err}"
            raise ApiError(detail, path=path, query=clean, status=None) from err
        if response.status_code >= 400:
            detail = (
                f"API returned status={response.status_code} for path={path} "
                f"query={clean} body={response.text}"
            )
            raise ApiError(detail, path=path, query=clean, status=response.status_code)
        try:
            payload = response.json()
        except ValueError as err:
            detail = (
                f"API returned non-JSON payload for path={path} query={clean} "
                f"body={response.text}"
            )
            raise ApiError(detail, path=path, query=clean, status=response.status_code) from err
        if isinstance(payload, dict):
            return payload
        detail = f"API returned non-object JSON for path={path} query={clean}"
        raise ApiError(detail, path=path, query=clean, status=response.status_code)
