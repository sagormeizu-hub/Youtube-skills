#!/usr/bin/env python3
"""Measure audio loudness against YouTube's -14 LUFS target.

Wraps ffmpeg's loudnorm analysis (ffmpeg must be installed). Reports
integrated loudness, true peak, and loudness range with a pass/fix
verdict. `--from-json` re-reads a saved loudnorm JSON block, which is
how the tests exercise the verdict logic without ffmpeg.

Examples:
    python3 loudness.py video.mp4
    python3 loudness.py narration.wav --json
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

TARGET_LUFS = -14.0
TOLERANCE = 1.0
MAX_TRUE_PEAK = -1.0


def verdict(stats: dict) -> dict:
    integrated = float(stats["input_i"])
    true_peak = float(stats["input_tp"])
    issues = []
    if integrated < TARGET_LUFS - TOLERANCE:
        issues.append(
            f"integrated {integrated:.1f} LUFS is quieter than "
            f"{TARGET_LUFS:.0f} LUFS; raise gain by about "
            f"{TARGET_LUFS - integrated:.1f} dB")
    elif integrated > TARGET_LUFS + TOLERANCE:
        issues.append(
            f"integrated {integrated:.1f} LUFS is louder than "
            f"{TARGET_LUFS:.0f} LUFS; YouTube will turn it down, "
            "wasting headroom")
    if true_peak > MAX_TRUE_PEAK:
        issues.append(
            f"true peak {true_peak:.1f} dBTP exceeds {MAX_TRUE_PEAK:.0f} "
            "dBTP; add a limiter")
    return {
        "integrated_lufs": integrated,
        "true_peak_dbtp": true_peak,
        "loudness_range_lu": float(stats.get("input_lra", 0)),
        "target_lufs": TARGET_LUFS,
        "issues": issues,
        "verdict": "pass" if not issues else "fix",
    }


def measure(path: Path) -> dict:
    proc = subprocess.run(
        ["ffmpeg", "-i", str(path), "-vn",
         "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, timeout=600)
    match = re.search(r"\{\s*\"input_i\".*?\}", proc.stderr, re.DOTALL)
    if not match:
        raise RuntimeError("ffmpeg loudnorm produced no stats; "
                           "is ffmpeg installed and the file readable?")
    return verdict(json.loads(match.group(0)))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", nargs="?", help="audio or video file")
    parser.add_argument("--from-json", help="saved loudnorm JSON file")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.from_json:
            stats = json.loads(Path(args.from_json).read_text("utf-8"))
            result = verdict(stats)
        elif args.media:
            result = measure(Path(args.media))
        else:
            parser.error("give a media file or --from-json")
    except (RuntimeError, FileNotFoundError, KeyError, ValueError) as exc:
        print(f"loudness check failed: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"integrated {result['integrated_lufs']:.1f} LUFS "
              f"(target {TARGET_LUFS:.0f}), true peak "
              f"{result['true_peak_dbtp']:.1f} dBTP "
              f"-> {result['verdict'].upper()}")
        for issue in result["issues"]:
            print(f"  - {issue}")
    return 0 if result["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
