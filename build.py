#!/usr/bin/env python3
"""Builds every pack in packs/ and writes index.json.

Usage: build.py <android-app checkout>

Runs tools/sounds/pack.py of the Hush app for each packs/<id>/pack.toml, writes the
.hushpack files to build/ and lists them in index.json with the URL of their
release asset: tag <id>-v<version>, file <id>-<version>.hushpack.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RELEASES = "https://github.com/moonwhaler/hush-sounds/releases/download"
INDEX_FORMAT = 1


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pack_tool = Path(sys.argv[1]).resolve() / "tools" / "sounds" / "pack.py"
    entries = []
    for pack_dir in sorted(path.parent for path in (ROOT / "packs").glob("*/pack.toml")):
        output = subprocess.run(
            [sys.executable, str(pack_tool), str(pack_dir), str(ROOT / "build")],
            check=True, capture_output=True, text=True,
        ).stdout
        entry = json.loads(output[output.index("{"):])
        entry["url"] = f"{RELEASES}/{entry['id']}-v{entry['version']}/{entry['id']}-{entry['version']}.hushpack"
        entries.append(entry)
        print(f"built {entry['id']} {entry['version']} ({entry['size']} bytes)")
    index = {"format": INDEX_FORMAT, "packs": entries}
    (ROOT / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
