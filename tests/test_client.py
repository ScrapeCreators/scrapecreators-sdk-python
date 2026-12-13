"""Unit tests for the ScrapeCreators Python SDK."""
from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from scrapecreators import (
    OPERATIONS,
    AsyncScrapeCreators,
    ScrapeCreators,
    ScrapeCreatorsError,
)


def test_generated_operations_count() -> None:
    assert len(OPERATIONS) >= 180
    names = {op[0] for op in OPERATIONS}
    assert "get_v1_tiktok_profile" in names
    assert "get_v1_instagram_profile" in names
    assert "get_v1_youtube_video_transcript" in names
    assert "get_v1_reddit_search" in names


def test_sync_get_sends_api_key_and_query_params() -> None:
    seen: dict = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["method"] = request.method
        seen["url"] = str(request.url)
        seen["api_key"] = request.headers.get("x-api-key")
        return httpx.Response(200, json={"success": True, "user": {"uniqueId": "mrbeast"}})

    transport = httpx.MockTransport(handler)
    with ScrapeCreators(api_key="test-key", http_client=httpx.Client(transport=transport)) as sc:
        res = sc.get_v1_tiktok_profile(handle="mrbeast", trim=True)

    assert res["user"]["uniqueId"] == "mrbeast"
    assert seen["method"] == "GET"
    assert seen["api_key"] == "test-key"
    assert "handle=mrbeast" in seen["url"]
    assert "trim=true" in seen["url"]


def test_env_var_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SCRAPE_CREATORS_API_KEY", "env-key-123")
    with ScrapeCreators() as sc:
        assert sc.api_key == "env-key-123"


def test_missing_api_key_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SCRAPE_CREATORS_API_KEY", raising=False)
    with pytest.raises(ValueError, match="API key is required"):
        ScrapeCreators()


def test_non_2xx_raises_scrapecreators_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(404, json={"error": "Profile not found"}, headers={"x-req": "abc"})

    transport = httpx.MockTransport(handler)
    with ScrapeCreators(api_key="test-key", http_client=httpx.Client(transport=transport)) as sc:
        with pytest.raises(ScrapeCreatorsError) as exc_info:
            sc.get_v1_instagram_profile(handle="missing")

    err = exc_info.value
    assert err.status == 404
    assert err.body == {"error": "Profile not found"}
    assert err.headers.get("x-req") == "abc"


def test_post_sends_json_body() -> None:
    seen: dict = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["method"] = request.method
        seen["json"] = json.loads(request.content.decode("utf-8"))
        return httpx.Response(200, json={"ok": True})

    transport = httpx.MockTransport(handler)
    with ScrapeCreators(api_key="test-key", http_client=httpx.Client(transport=transport)) as sc:
        res = sc.post("/v1/example", json_body={"url": "https://example.com"})

    assert res == {"ok": True}
    assert seen["method"] == "POST"
    assert seen["json"] == {"url": "https://example.com"}


@pytest.mark.asyncio
async def test_async_client_get() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.headers.get("x-api-key") == "async-key"
        return httpx.Response(200, json={"transcript_only_text": "hello world"})

    transport = httpx.MockTransport(handler)
    async with AsyncScrapeCreators(api_key="async-key", http_client=httpx.AsyncClient(transport=transport)) as sc:
        res = await sc.get_v1_youtube_video_transcript(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")

    assert res["transcript_only_text"] == "hello world"


def test_generated_file_matches_openapi() -> None:
    import sys

    scripts_dir = str(Path(__file__).resolve().parent.parent / "scripts")
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    import generate  # type: ignore

    spec = json.loads(generate.SPEC_PATH.read_text(encoding="utf-8"))
    expected = generate.render(spec)
    actual = generate.OUT_PATH.read_text(encoding="utf-8")
    assert actual == expected
