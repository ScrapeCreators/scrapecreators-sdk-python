"""Verify src/scrapecreators/_generated.py is up to date with openapi/openapi.json."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from generate import OUT_PATH, SPEC_PATH, render


def main() -> None:
    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
    expected = render(spec)
    actual = OUT_PATH.read_text(encoding="utf-8") if OUT_PATH.exists() else ""
    if actual != expected:
        print("ERROR: src/scrapecreators/_generated.py is out of sync with openapi/openapi.json.", file=sys.stderr)
        print("Run `python3 scripts/generate.py` to update it.", file=sys.stderr)
        sys.exit(1)
    print("OK: _generated.py matches openapi/openapi.json")


if __name__ == "__main__":
    main()
