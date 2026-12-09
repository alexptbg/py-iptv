#!/usr/bin/env python3
"""Generate a JSON link list from the generated M3U8 playlists.

Produces one artifact next to this script (in ``M3U8/``):

* ``links.json`` – the full channel list from ``TV.m3u8`` (base channels plus
                   live events), ordered exactly like the source playlist, as
                   a JSON array of objects with the channel name, stream URL,
                   group title and logo URL (empty string when absent).

Falls back to ``base.m3u8`` when ``TV.m3u8`` has not been generated yet.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).parent

TV_FILE = HERE / "TV.m3u8"

BASE_FILE = HERE / "base.m3u8"

JSON_FILE = HERE / "links.json"

NAME_RE = re.compile(r'tvg-name="([^"]*)"')

GROUP_RE = re.compile(r'group-title="([^"]*)"')

LOGO_RE = re.compile(r'tvg-logo="([^"]*)"')


def parse_m3u8(path: Path) -> list[dict[str, str]]:
    """Return an ordered list of channel dicts: ``name``, ``url``, ``group``, ``logo``."""

    entries: list[dict[str, str]] = []

    name = ""
    group = ""
    logo = ""

    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("#EXTINF:"):
            group = GROUP_RE.search(line).group(1) if GROUP_RE.search(line) else "Ungrouped"

            if (match := NAME_RE.search(line)):
                name = match[1]

            else:
                name = line.rsplit(",", 1)[-1].strip()

            logo = LOGO_RE.search(line)[1] if LOGO_RE.search(line) else ""

        elif line.startswith("http"):
            entries.append(
                {
                    "name": name,
                    "url": line,
                    "group": group,
                    "logo": logo,
                }
            )

            name = ""
            logo = ""

    return entries


def main() -> None:
    source = TV_FILE if TV_FILE.exists() else BASE_FILE

    if not source.exists():
        print("skip: TV.m3u8 (or base.m3u8) not found")

        return

    entries = parse_m3u8(source)

    JSON_FILE.write_text(
        json.dumps(entries, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(entries)} channel(s) from {source.name} -> {JSON_FILE.resolve()}")


if __name__ == "__main__":
    main()