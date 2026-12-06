#!/usr/bin/env python3
"""Downloads the recordings listed in sources.json from Wikimedia Commons into cache/."""

import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "cache"
USER_AGENT = "HushSounds/1.0 (https://github.com/moonwhaler/hush-sounds)"


def main():
    CACHE.mkdir(exist_ok=True)
    for source in json.loads((ROOT / "sources.json").read_text()):
        target = CACHE / source["file"]
        if target.exists():
            continue
        request = urllib.request.Request(source["url"], headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=120) as response:
            target.write_bytes(response.read())
        print(f"fetched {source['file']}")
        time.sleep(5)


if __name__ == "__main__":
    main()
