"""Synchronous and asynchronous HTTP clients for the ScrapeCreators API."""
from __future__ import annotations

import os
from typing import Any, Mapping

import httpx

from ._generated import _AsyncGeneratedMixin, _SyncGeneratedMixin
from .errors import ScrapeCreatorsError

DEFAULT_BASE_URL = "https://api.scrapecreators.com"
DEFAULT_TIMEOUT = 30.0


def _resolve_api_key(api_key: str | None) -> str:
    key = api_key or os.environ.get("SCRAPE_CREATORS_API_KEY") or ""
    if not key:
        raise ValueError(
            "A ScrapeCreators API key is required. Pass api_key=... or set SCRAPE_CREATORS_API_KEY."
        )
    return key


def _normalize_timeout(timeout: float | None) -> float | None:
    if timeout is None or timeout == 0:
        return None
    return float(timeout)


def _clean_params(params: Mapping[str, Any] | None) -> dict[str, Any]:
    if not params:
        return {}
    cleaned: dict[str, Any] = {}
    for key, value in params.items():
        if value is None:
            continue
        if isinstance(value, bool):
            cleaned[key] = "true" if value else "false"
        else:
            cleaned[key] = value
    return cleaned


def _parse_response(response: httpx.Response) -> Any:
    content_type = response.headers.get("content-type", "")
    if "json" in content_type.lower():
        try:
            body: Any = response.json()
        except ValueError:
            body = response.text
    else:
        try:
            body = response.json()
        except ValueError:
            body = response.text

    if response.status_code < 200 or response.status_code >= 300:
        raise ScrapeCreatorsError(
            status=response.status_code,
            body=body,
            headers=response.headers,
        )
    return body


class ScrapeCreators(_SyncGeneratedMixin):
    """Synchronous client for the ScrapeCreators social media scraping API.

    Args:
        api_key: ScrapeCreators API key. Falls back to ``SCRAPE_CREATORS_API_KEY``.
        base_url: API base URL. Defaults to ``https://api.scrapecreators.com``.
        timeout: Default request timeout in seconds (``0`` or ``None`` disables timeout).
        headers: Optional default headers merged into every request.
        http_client: Optional custom ``httpx.Client`` instance.
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float | None = DEFAULT_TIMEOUT,
        headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        self.api_key = _resolve_api_key(api_key)
        self.base_url = base_url.rstrip("/")
        self.timeout = _normalize_timeout(timeout)
        self._default_headers = {
            "x-api-key": self.api_key,
            "accept": "application/json",
            **(dict(headers) if headers else {}),
        }
        self._owns_client = http_client is None
        self._client = http_client or httpx.Client(
            base_url=self.base_url,
            headers=self._default_headers,
            timeout=self.timeout,
        )

    def __enter__(self) -> "ScrapeCreators":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    def close(self) -> None:
        if self._owns_client:
            self._client.close()

    def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json_body: Any = None,
        timeout: float | None = ...,  # type: ignore[assignment]
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an authenticated request to any ScrapeCreators API route."""
        req_headers = dict(self._default_headers)
        if headers:
            req_headers.update(headers)
        kwargs: dict[str, Any] = {
            "params": _clean_params(params) or None,
            "headers": req_headers,
        }
        if json_body is not None:
            kwargs["json"] = json_body
        if timeout is not ...:
            kwargs["timeout"] = _normalize_timeout(timeout)

        url = path if path.startswith("http") else f"{self.base_url}{path}"
        response = self._client.request(method.upper(), url, **kwargs)
        return _parse_response(response)

    def get(
        self,
        path: str,
        params: Mapping[str, Any] | None = None,
        *,
        timeout: float | None = ...,  # type: ignore[assignment]
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        return self.request("GET", path, params=params, timeout=timeout, headers=headers)

    def post(
        self,
        path: str,
        json_body: Any = None,
        *,
        params: Mapping[str, Any] | None = None,
        timeout: float | None = ...,  # type: ignore[assignment]
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        return self.request("POST", path, params=params, json_body=json_body, timeout=timeout, headers=headers)


class AsyncScrapeCreators(_AsyncGeneratedMixin):
    """Asynchronous client for the ScrapeCreators social media scraping API."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float | None = DEFAULT_TIMEOUT,
        headers: Mapping[str, str] | None = None,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self.api_key = _resolve_api_key(api_key)
        self.base_url = base_url.rstrip("/")
        self.timeout = _normalize_timeout(timeout)
        self._default_headers = {
            "x-api-key": self.api_key,
            "accept": "application/json",
            **(dict(headers) if headers else {}),
        }
        self._owns_client = http_client is None
        self._client = http_client or httpx.AsyncClient(
            base_url=self.base_url,
            headers=self._default_headers,
            timeout=self.timeout,
        )

    async def __aenter__(self) -> "AsyncScrapeCreators":
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json_body: Any = None,
        timeout: float | None = ...,  # type: ignore[assignment]
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an authenticated async request to any ScrapeCreators API route."""
        req_headers = dict(self._default_headers)
        if headers:
            req_headers.update(headers)
        kwargs: dict[str, Any] = {
            "params": _clean_params(params) or None,
            "headers": req_headers,
        }
        if json_body is not None:
            kwargs["json"] = json_body
        if timeout is not ...:
            kwargs["timeout"] = _normalize_timeout(timeout)

        url = path if path.startswith("http") else f"{self.base_url}{path}"
        response = await self._client.request(method.upper(), url, **kwargs)
        return _parse_response(response)

    async def get(
        self,
        path: str,
        params: Mapping[str, Any] | None = None,
        *,
        timeout: float | None = ...,  # type: ignore[assignment]
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        return await self.request("GET", path, params=params, timeout=timeout, headers=headers)

    async def post(
        self,
        path: str,
        json_body: Any = None,
        *,
        params: Mapping[str, Any] | None = None,
        timeout: float | None = ...,  # type: ignore[assignment]
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        return await self.request("POST", path, params=params, json_body=json_body, timeout=timeout, headers=headers)
