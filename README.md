# ScrapeCreators Python SDK

Official Python SDK for the [ScrapeCreators API](https://scrapecreators.com) — real-time public social media and creator data across TikTok, Instagram, YouTube, X (Twitter), Facebook, Facebook Ad Library, Reddit, Threads, Pinterest, Bluesky, Snapchat, Twitch, Kick, Spotify, and 20+ platforms.

Generated deterministically from ScrapeCreators' published OpenAPI 3.1 contract covering **209 documented endpoints**, with both synchronous (`ScrapeCreators`) and async (`AsyncScrapeCreators`) clients powered by `httpx`.

## Install

```bash
pip install scrapecreators
```

Optional LangChain / LangGraph tool wrappers:

```bash
pip install "scrapecreators[langchain]"
```

Python 3.9 or newer is required.

## Quickstart

Get 100 free API credits (no credit card required) at [app.scrapecreators.com](https://app.scrapecreators.com).

```python
from scrapecreators import ScrapeCreators

# Reads SCRAPE_CREATORS_API_KEY from the environment if api_key is omitted
with ScrapeCreators(api_key="YOUR_API_KEY") as sc:
    # TikTok profile
    profile = sc.get_v1_tiktok_profile(handle="mrbeast")
    print(profile["user"]["uniqueId"], profile["stats"]["followerCount"])

    # YouTube video transcript
    transcript = sc.get_v1_youtube_video_transcript(
        url="https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    )
    print(transcript["transcript_only_text"][:200])

    # Instagram profile
    ig = sc.get_v1_instagram_profile(handle="nike")
    print(ig["data"]["user"]["username"])
```

## Async Usage

```python
import asyncio
from scrapecreators import AsyncScrapeCreators

async def main():
    async with AsyncScrapeCreators(api_key="YOUR_API_KEY") as sc:
        results = await asyncio.gather(
            sc.get_v1_tiktok_profile(handle="mrbeast"),
            sc.get_v1_instagram_profile(handle="nike"),
            sc.get_v1_reddit_search(query="web scraping api"),
        )
        print(len(results))

asyncio.run(main())
```

## LangChain / AI Agents Integration

```python
from scrapecreators.langchain import get_langchain_tools

tools = get_langchain_tools(api_key="YOUR_API_KEY")
# Pass `tools` directly to LangGraph / LangChain agents
```

## Error Handling

Non-2xx responses raise `ScrapeCreatorsError` with `.status`, `.body`, and `.headers`:

```python
from scrapecreators import ScrapeCreators, ScrapeCreatorsError

with ScrapeCreators() as sc:
    try:
        sc.get_v1_instagram_profile(handle="nonexistent_account_xyz")
    except ScrapeCreatorsError as err:
        print(err.status, err.body)
```

## Pricing & Docs

- **Free starter:** 100 free credits, no credit card
- **Pay-as-you-go:** $47 for 25,000 non-expiring credits ($1.88 / 1k requests); $497 for 500,000 ($0.99 / 1k)
- **Full API reference:** [docs.scrapecreators.com](https://docs.scrapecreators.com)
- **Pricing:** [scrapecreators.com/pricing](https://scrapecreators.com/pricing)
- **MCP & AI Agent Skills:** [scrapecreators.com/skills](https://scrapecreators.com/skills)

## Development

```bash
python3 scripts/generate.py
python3 scripts/check_generated.py
pytest -v
```
