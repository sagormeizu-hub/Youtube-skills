#!/usr/bin/env python3
"""Check a YouTube thumbnail file against upload and feed rules.

Stdlib only. Reads JPEG/PNG headers for dimensions, checks file size
against YouTube's 2 MB custom-thumbnail limit, aspect ratio, and —
when Pillow happens to be installed — rough brightness/contrast so a
muddy thumbnail is flagged before upload. The 120px legibility test
still needs human eyes; this tool prints the reminder.

Examples:
    python3 thumbcheck.py thumbnail.jpg
    python3 thumbcheck.py thumbnail.jpg --json
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path

MAX_BYTES = 2 * 1024 * 1024
TARGET_W, TARGET_H = 1280, 720


def png_size(data: bytes) -> tuple[int, int] | None:
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_size(data: bytes) -> tuple[int, int] | None:
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    return None


def contrast_stats(path: Path) -> dict | None:
    """Optional Pillow pass: mean brightness and contrast spread."""
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(path) as img:
            grey = img.convert("L").resize((160, 90))
            pixels = list(grey.getdata())
    except Exception:
        return None
    mean = sum(pixels) / len(pixels)
    variance = sum((p - mean) ** 2 for p in pixels) / len(pixels)
    return {"mean_brightness": round(mean, 1),
            "contrast_stddev": round(variance ** 0.5, 1)}


def check(path: Path) -> dict:
    data = path.read_bytes()
    size = png_size(data) or jpeg_size(data)
    issues: list[str] = []
    if size is None:
        issues.append("not a readable JPEG or PNG")
        width = height = None
    else:
        width, height = size
        if (width, height) != (TARGET_W, TARGET_H):
            issues.append(
                f"dimensions {width}x{height}, target {TARGET_W}x{TARGET_H}")
        if height and abs(width / height - 16 / 9) > 0.02:
            issues.append("aspect ratio is not 16:9")
    if len(data) > MAX_BYTES:
        issues.append(f"file is {len(data)} bytes, over the 2 MB limit")
    stats = contrast_stats(path)
    if stats:
        if stats["contrast_stddev"] < 35:
            issues.append("low contrast spread; may look muddy at 120px")
        if stats["mean_brightness"] < 45:
            issues.append("very dark overall; check phone daylight legibility")
        if stats["mean_brightness"] > 215:
            issues.append("very bright overall; text may wash out")
    return {
        "file": str(path),
        "width": width,
        "height": height,
        "bytes": len(data),
        "contrast": stats,
        "issues": issues,
        "verdict": "pass" if not issues else "fix",
        "reminder": "Shrink to 120px wide: one focal point and the "
                    "text must still read. Human eyes decide.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("thumbnail", help="JPEG or PNG thumbnail file")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    path = Path(args.thumbnail)
    if not path.is_file():
        print(f"no such file: {path}", file=sys.stderr)
        return 2
    result = check(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{result['file']}: {result['width']}x{result['height']}, "
              f"{result['bytes']} bytes -> {result['verdict'].upper()}")
        for issue in result["issues"]:
            print(f"  - {issue}")
        print(f"  {result['reminder']}")
    return 0 if result["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
