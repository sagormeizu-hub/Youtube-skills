#!/usr/bin/env python3
"""Rank videos by how far each beat its own channel's median views.

Input is a JSON list of objects with channel, title, views, and
optionally url and duration. Channels with fewer than 4 videos are
skipped (a median from 1-3 videos is not a baseline) and reported.

Examples:
    python3 outlier.py collected.json
    python3 outlier.py collected.json --min 3 --top 10 --json
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

MIN_VIDEOS_PER_CHANNEL = 4


def parse_views(value: object) -> float:
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        cleaned = value.replace(",", "").strip()
        multiplier = 1.0
        if cleaned[-1:].casefold() in {"k", "m", "b"}:
            multiplier = {"k": 1e3, "m": 1e6, "b": 1e9}[cleaned[-1].casefold()]
            cleaned = cleaned[:-1]
        return float(cleaned) * multiplier
    raise ValueError(f"views must be a number, got {value!r}")


def find_outliers(videos: list[dict], minimum: float, top: int) -> dict:
    by_channel: dict[str, list[dict]] = defaultdict(list)
    for i, video in enumerate(videos):
        if not isinstance(video, dict):
            raise ValueError(f"item {i} is not an object")
        channel = str(video.get("channel", "")).strip()
        if not channel:
            raise ValueError(f"item {i} is missing 'channel'")
        if "views" not in video:
            raise ValueError(f"item {i} ({channel}) is missing 'views'")
        entry = dict(video)
        entry["channel"] = channel
        entry["views"] = parse_views(video["views"])
        by_channel[channel].append(entry)

    skipped = []
    ranked = []
    for channel, entries in by_channel.items():
        if len(entries) < MIN_VIDEOS_PER_CHANNEL:
            skipped.append({"channel": channel, "videos": len(entries),
                            "reason": f"fewer than {MIN_VIDEOS_PER_CHANNEL} videos; no reliable median"})
            continue
        median = statistics.median(e["views"] for e in entries)
        if median <= 0:
            skipped.append({"channel": channel, "videos": len(entries),
                            "reason": "channel median views is zero"})
            continue
        for entry in entries:
            multiple = entry["views"] / median
            if multiple >= minimum:
                ranked.append({
                    "channel": channel,
                    "title": entry.get("title", ""),
                    "views": entry["views"],
                    "channel_median_views": median,
                    "multiple": round(multiple, 2),
                    "url": entry.get("url"),
                    "duration": entry.get("duration"),
                })
    ranked.sort(key=lambda r: r["multiple"], reverse=True)
    return {
        "tool": "outlier",
        "note": "Multiple = views / own-channel median. Descriptive, not a virality guarantee.",
        "min_multiple": minimum,
        "channels_seen": len(by_channel),
        "skipped_channels": skipped,
        "outliers": ranked[:top],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="JSON file: list of {channel,title,views,url,duration}")
    parser.add_argument("--min", type=float, default=2.0, dest="minimum",
                        help="minimum multiple over channel median (default 2.0)")
    parser.add_argument("--top", type=int, default=20, help="max rows to show (default 20)")
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.exit(2, "error: --top must be at least 1\n")

    try:
        raw = json.loads(Path(args.file).read_text(encoding="utf-8"))
    except OSError as exc:
        parser.exit(2, f"error: cannot read {args.file}: {exc}\n")
    except json.JSONDecodeError as exc:
        parser.exit(2, f"error: {args.file} is not valid JSON: {exc}\n")
    videos = raw.get("videos") if isinstance(raw, dict) else raw
    if not isinstance(videos, list):
        parser.exit(2, "error: expected a JSON list of videos (or an object with a 'videos' list)\n")

    try:
        payload = find_outliers(videos, args.minimum, args.top)
    except ValueError as exc:
        parser.exit(2, f"error: {exc}\n")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"Outliers at >= {args.minimum}x own-channel median "
              "(descriptive, not a virality guarantee)")
        for rank, r in enumerate(payload["outliers"], 1):
            print(f"{rank}. {r['multiple']}x  {r['title']}  "
                  f"[{r['channel']}: {r['views']:,.0f} views vs median {r['channel_median_views']:,.0f}]")
            if r["url"]:
                print(f"   {r['url']}")
        if not payload["outliers"]:
            print("   none at this threshold")
        for s in payload["skipped_channels"]:
            print(f"skipped: {s['channel']} ({s['videos']} videos) - {s['reason']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
