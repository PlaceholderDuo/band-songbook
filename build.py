#!/usr/bin/env python3
import json
import os
import sys

REAPER_SONGS = os.path.expanduser("~/ReaperSongs")
OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "songs.json")

songs = []

for folder in sorted(os.listdir(REAPER_SONGS)):
    meta_path = os.path.join(REAPER_SONGS, folder, "meta.json")
    if not os.path.isfile(meta_path):
        continue
    try:
        with open(meta_path, "r") as f:
            meta = json.load(f)
    except (json.JSONDecodeError, IOError):
        print(f"Warning: could not read {meta_path}", file=sys.stderr)
        continue

    title = meta.get("title", "")
    artist = meta.get("artist", "")
    if not title and not artist:
        continue

    songs.append({
        "title": title.strip() if title else folder,
        "artist": artist.strip() if artist else "",
        "bpm": meta.get("bpm", ""),
        "key": meta.get("key", ""),
        "notes": meta.get("notes", ""),
    })

songs.sort(key=lambda s: (s["title"].casefold(), s["artist"].casefold()))

with open(OUTPUT, "w") as f:
    json.dump(songs, f, indent=2)

print(f"Wrote {len(songs)} songs to {OUTPUT}")
