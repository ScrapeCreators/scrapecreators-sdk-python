"""Optional LangChain / LangGraph tool wrappers for ScrapeCreators."""
from __future__ import annotations

import json
from typing import Any

from .client import ScrapeCreators


def _dumps(data: Any) -> str:
    return json.dumps(data, ensure_ascii=False)


def get_langchain_tools(api_key: str | None = None, *, client: ScrapeCreators | None = None) -> list[Any]:
    """Return ready-to-use LangChain ``StructuredTool`` instances for top social research tasks.

    Requires ``pip install "scrapecreators[langchain]"``.
    """
    try:
        from langchain_core.tools import StructuredTool
    except ImportError as exc:
        raise ImportError(
            'Install optional langchain extras first: pip install "scrapecreators[langchain]"'
        ) from exc

    sc = client or ScrapeCreators(api_key=api_key)

    return [
        StructuredTool.from_function(
            func=lambda handle: _dumps(sc.get_v1_tiktok_profile(handle=handle)),
            name="scrapecreators_tiktok_profile",
            description="Fetch real-time public TikTok profile metadata, bio, and follower/video counts by handle.",
        ),
        StructuredTool.from_function(
            func=lambda url: _dumps(sc.get_v1_tiktok_video_transcript(url=url)),
            name="scrapecreators_tiktok_transcript",
            description="Fetch the spoken transcript of a public TikTok video by URL.",
        ),
        StructuredTool.from_function(
            func=lambda handle: _dumps(sc.get_v1_instagram_profile(handle=handle)),
            name="scrapecreators_instagram_profile",
            description="Fetch real-time public Instagram profile metadata, bio, and follower count by handle.",
        ),
        StructuredTool.from_function(
            func=lambda handle: _dumps(sc.get_v1_instagram_user_reels(handle=handle)),
            name="scrapecreators_instagram_reels",
            description="Fetch recent public Instagram Reels for a creator handle.",
        ),
        StructuredTool.from_function(
            func=lambda url, language=None: _dumps(sc.get_v1_youtube_video_transcript(url=url, language=language)),
            name="scrapecreators_youtube_transcript",
            description="Fetch timestamped captions and full transcript text for a public YouTube video or Short URL.",
        ),
        StructuredTool.from_function(
            func=lambda query: _dumps(sc.get_v1_facebook_ad_library_search_companies(query=query)),
            name="scrapecreators_facebook_ad_library_companies",
            description="Search advertisers/companies in the Meta Facebook Ad Library by name.",
        ),
        StructuredTool.from_function(
            func=lambda query: _dumps(sc.get_v1_reddit_search(query=query)),
            name="scrapecreators_reddit_search",
            description="Search public Reddit posts across subreddits by keyword query.",
        ),
    ]
