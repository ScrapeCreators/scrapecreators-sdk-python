"""Exceptions for the ScrapeCreators Python SDK."""
from __future__ import annotations

from typing import Any, Mapping


class ScrapeCreatorsError(Exception):
    """Raised when the ScrapeCreators API returns a non-2xx HTTP response."""

    def __init__(
        self,
        status: int,
        body: Any,
        headers: Mapping[str, str],
        message: str | None = None,
    ) -> None:
        self.status = status
        self.body = body
        self.headers = dict(headers)
        if message is None:
            detail = ""
            if isinstance(body, dict):
                detail = str(body.get("message") or body.get("error") or "")
            elif isinstance(body, str):
                detail = body[:200]
            message = f"ScrapeCreators API error (HTTP {status})" + (f": {detail}" if detail else "")
        super().__init__(message)
