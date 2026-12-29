#!/usr/bin/env python3
"""Read an audience-retention CSV export and name the biggest leak.

Flexible columns: a time column (seconds, timestamp, or % elapsed) and
a retention column (% watching). Optionally map % elapsed to seconds
with --duration and show what was being said at each cliff from an
SRT transcript.

Examples:
    python3 retention.py retention.csv
    python3 retention.py retention.csv --duration 300 --transcript video.srt
    python3 retention.py retention.csv --json
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path


def parse_timestamp(value: str) -> float | None:
    parts = value.strip().split(":")
    if len(parts) in (2, 3) and all(p.replace(".", "", 1).isdigit() for p in parts):
        nums = [float(p) for p in parts]
        return nums[-1] + 60 * nums[-2] + (3600 * nums[0] if len(nums) == 3 else 0)
    return None


def parse_number(value: object) -> float | None:
    if value is None:
        return None
    text = str(value).strip().replace("%", "").replace(",", "")
    stamp = parse_timestamp(text)
    if stamp is not None:
        return stamp
    try:
        return float(text)
    except ValueError:
        return None


def pick_columns(fieldnames: list[str]) -> tuple[str, str]:
    lowered = {name: name.casefold() for name in fieldnames}
    retention_col = next(
        (n for n, low in lowered.items()
         if any(k in low for k in ("retention", "audience", "watching", "viewers"))),
        None,
    )
    time_col = next(
        (n for n, low in lowered.items()
         if n != retention_col and any(k in low for k in
                                       ("elapsed", "time", "second", "timestamp", "position", "%"))),
        None,
    )
    if retention_col is None or time_col is None:
        raise ValueError(
            f"could not find time + retention columns in {fieldnames}; "
            "expected something like 'Elapsed (%)' and 'Audience retention (%)'"
        )
    return time_col, retention_col


def parse_srt(path: str) -> list[dict]:
    text = Path(path).read_text(encoding="utf-8-sig")
    cues = []
    pattern = re.compile(
        r"(\d{1,2}:\d{2}:\d{2})[,.](\d{1,3})\s*-->\s*(\d{1,2}:\d{2}:\d{2})[,.](\d{1,3})\s*\n(.*?)(?=\n\s*\n|\Z)",
        re.DOTALL,
    )
    for match in pattern.finditer(text):
        start = parse_timestamp(match.group(1)) + int(match.group(2)) / 1000
        end = parse_timestamp(match.group(3)) + int(match.group(4)) / 1000
        spoken = re.sub(r"<[^>]+>", "", match.group(5)).replace("\n", " ").strip()
        cues.append({"start": start, "end": end, "text": spoken})
    return cues


def spoken_near(cues: list[dict], seconds: float) -> str | None:
    for cue in cues:
        if cue["start"] <= seconds <= cue["end"]:
            return cue["text"]
    if cues:
        nearest = min(cues, key=lambda c: min(abs(c["start"] - seconds), abs(c["end"] - seconds)))
        if min(abs(nearest["start"] - seconds), abs(nearest["end"] - seconds)) <= 5:
            return nearest["text"]
    return None


def interpolate(points: list[tuple[float, float]], x: float) -> float:
    if x <= points[0][0]:
        return points[0][1]
    if x >= points[-1][0]:
        return points[-1][1]
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        if x1 <= x <= x2:
            return y1 if x2 == x1 else y1 + (y2 - y1) * (x - x1) / (x2 - x1)
    return points[-1][1]


def fmt_time(seconds: float | None, percent: float | None) -> str:
    if seconds is not None:
        m, s = divmod(int(round(seconds)), 60)
        return f"{m}:{s:02d}"
    return f"{percent:.0f}% elapsed" if percent is not None else "?"


def analyse(rows: list[dict], duration: float | None, cues: list[dict]) -> dict:
    if len(rows) < 3:
        raise ValueError("need at least 3 retention data points")
    rows.sort(key=lambda r: r["x"])
    # Decide whether x is % elapsed or seconds.
    time_is_percent = rows[-1]["x"] <= 100.5 and rows[0]["x"] >= 0 and (
        duration is not None and rows[-1]["x"] <= 100.5 and rows[-1]["x"] < duration * 0.6
        or rows[-1]["x"] <= 100.5 and duration is None and rows[-1]["x"] > 90
    )
    # The header hint recorded during parsing wins when present.
    if rows[0].get("x_is_percent") is not None:
        time_is_percent = bool(rows[0]["x_is_percent"])

    def to_seconds(x: float) -> float | None:
        if not time_is_percent:
            return x
        return x / 100 * duration if duration else None

    def to_percent(x: float) -> float | None:
        if time_is_percent:
            return x
        return x / duration * 100 if duration else None

    points = [(r["x"], r["retention"]) for r in rows]
    start_retention = points[0][1]

    # Hook leak: loss by 30s, or by the first 10% when seconds unknown.
    if not time_is_percent or duration:
        hook_x = 30 if not time_is_percent else 30 / duration * 100
        hook_label = "by 0:30"
    else:
        hook_x = 10.0
        hook_label = "by first 10%"
    hook_retention = interpolate(points, min(hook_x, points[-1][0]))
    hook_leak = round(start_retention - hook_retention, 1)

    cliffs = []
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        drop = y1 - y2
        if drop <= 0:
            continue
        span_seconds = None
        s1, s2 = to_seconds(x1), to_seconds(x2)
        if s1 is not None and s2 is not None and s2 > s1:
            span_seconds = s2 - s1
        cliffs.append({
            "at": fmt_time(s1, to_percent(x1)),
            "at_seconds": round(s1, 1) if s1 is not None else None,
            "at_percent": round(to_percent(x1), 1) if to_percent(x1) is not None else None,
            "drop_points": round(drop, 1),
            "from_percent_watching": round(y1, 1),
            "to_percent_watching": round(y2, 1),
            "drop_per_second": round(drop / span_seconds, 2) if span_seconds else None,
            "spoken": spoken_near(cues, s1) if (cues and s1 is not None) else None,
        })
    cliffs.sort(key=lambda c: c["drop_points"], reverse=True)
    top_cliffs = cliffs[:3]

    # Mid-video slide: least-squares slope over the middle 20-80% span.
    lo = points[0][0] + 0.2 * (points[-1][0] - points[0][0])
    hi = points[0][0] + 0.8 * (points[-1][0] - points[0][0])
    mid = [(x, y) for x, y in points if lo <= x <= hi] or points
    n = len(mid)
    mean_x = sum(x for x, _ in mid) / n
    mean_y = sum(y for _, y in mid) / n
    denom = sum((x - mean_x) ** 2 for x, _ in mid)
    slope = sum((x - mean_x) * (y - mean_y) for x, y in mid) / denom if denom else 0.0
    if not time_is_percent:
        slide = {"points_per_minute": round(slope * 60, 2)}
    elif duration:
        slide = {"points_per_minute": round(slope * 100 / duration * 60, 2)}
    else:
        slide = {"points_per_10_percent_elapsed": round(slope * 10, 2)}

    biggest_cliff = top_cliffs[0] if top_cliffs else None
    if biggest_cliff and biggest_cliff["drop_points"] > hook_leak:
        biggest = {"type": "cliff", "at": biggest_cliff["at"],
                   "drop_points": biggest_cliff["drop_points"],
                   "spoken": biggest_cliff["spoken"]}
    else:
        biggest = {"type": "hook_leak", "at": hook_label,
                   "drop_points": hook_leak, "spoken": None}

    return {
        "tool": "retention",
        "note": "Descriptive reading of your export; causes need judgement, not just numbers.",
        "data_points": len(points),
        "time_axis": "percent_elapsed" if time_is_percent else "seconds",
        "start_retention_percent": round(start_retention, 1),
        "end_retention_percent": round(points[-1][1], 1),
        "hook_leak": {"label": hook_label, "loss_points": hook_leak,
                      "retention_at_point_percent": round(hook_retention, 1)},
        "biggest_cliffs": top_cliffs,
        "mid_slide": slide,
        "biggest_leak": biggest,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="retention CSV export")
    parser.add_argument("--duration", type=float, help="video duration in seconds")
    parser.add_argument("--transcript", help="SRT transcript, to show spoken text near cliffs")
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    args = parser.parse_args(argv)

    try:
        with open(args.file, newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames:
                parser.exit(2, f"error: {args.file} has no header row\n")
            time_col, retention_col = pick_columns(reader.fieldnames)
            x_is_percent = "%" in time_col or "percent" in time_col.casefold() \
                or "elapsed" in time_col.casefold()
            rows = []
            for raw in reader:
                x = parse_number(raw.get(time_col))
                y = parse_number(raw.get(retention_col))
                if x is None or y is None:
                    continue
                if y <= 1.0:
                    y *= 100  # fraction form, e.g. 0.72 means 72%
                rows.append({"x": x, "retention": y, "x_is_percent": x_is_percent})
    except OSError as exc:
        parser.exit(2, f"error: cannot read {args.file}: {exc}\n")
    except ValueError as exc:
        parser.exit(2, f"error: {exc}\n")

    cues: list[dict] = []
    if args.transcript:
        try:
            cues = parse_srt(args.transcript)
        except OSError as exc:
            parser.exit(2, f"error: cannot read {args.transcript}: {exc}\n")
        if not cues:
            parser.exit(2, f"error: no SRT cues found in {args.transcript}\n")

    try:
        payload = analyse(rows, args.duration, cues)
    except ValueError as exc:
        parser.exit(2, f"error: {exc}\n")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("Retention reading (descriptive; causes need judgement)")
        print(f"start {payload['start_retention_percent']}% watching -> "
              f"end {payload['end_retention_percent']}%  ({payload['data_points']} points)")
        hook = payload["hook_leak"]
        print(f"hook leak {hook['label']}: -{hook['loss_points']} points "
              f"(down to {hook['retention_at_point_percent']}%)")
        for cliff in payload["biggest_cliffs"]:
            line = (f"cliff at {cliff['at']}: -{cliff['drop_points']} points "
                    f"({cliff['from_percent_watching']}% -> {cliff['to_percent_watching']}%)")
            if cliff["spoken"]:
                line += f"  spoken: {cliff['spoken']!r}"
            print(line)
        print(f"mid-video slide: {payload['mid_slide']}")
        big = payload["biggest_leak"]
        print(f"BIGGEST LEAK: {big['type']} at {big['at']} (-{big['drop_points']} points)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
