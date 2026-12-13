"""Fetch latest https://docs.scrapecreators.com/openapi.json and regenerate SDK methods."""
from __future__ import annotations

import json
import urllib.request

from generate import SPEC_PATH, main as generate_main

OPENAPI_URL = "https://docs.scrapecreators.com/openapi.json"


def main() -> None:
    with urllib.request.urlopen(OPENAPI_URL, timeout=30) as resp:
        spec = json.loads(resp.read().decode("utf-8"))
    SPEC_PATH.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    generate_main()


if __name__ == "__main__":
    main()
