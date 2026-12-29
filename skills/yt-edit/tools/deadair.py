#!/usr/bin/env python3
"""Turn an SRT/VTT transcript into an edit decision list.

Finds long gaps between cues (suggesting a trim that keeps a breath),
filler-only cues, and repeated/restarted lines, with an estimate of
speech time saved if every suggestion is taken.

Examples:
    python3 deadair.py transcript.srt
    python3 deadair.py transcript.vtt --floor 0.6 --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FILLERS = {
    "um", "uh", "er", "erm", "hmm", "mm", "ah", "eh", "like", "you know",
    "আহ", "উম", "হুম", "মানে",
}
WORD_RE = re.compile(r"[^\W_]+", re.UNICODE)
CUE_RE = re.compile(
    r"(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{1,3})\s*-->\s*"
    r"(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{1,3})[^\n]*\n(.*?)(?=\n\s*\n|\Z)",
    re.DOTALL,
)


def _seconds(hours, minutes, seconds, millis) -> float:
    return (int(hours or 0) * 3600 + int(minutes) * 60 + int(seconds)
            + int(millis.ljust(3, "0")) / 1000)


def parse_cues(path: str) -> list[dict]:
    text = Path(path).read_text(encoding="utf-8-sig")
    cues = []
    for match in CUE_RE.finditer(text):
        start = _seconds(*match.group(1, 2, 3, 4))
        end = _seconds(*match.group(5, 6, 7, 8))
        spoken = re.sub(r"<[^>]+>", "", match.group(9)).replace("\n", " ").strip()
        if spoken:
            cues.append({"start": start, "end": max(end, start), "text": spoken})
    cues.sort(key=lambda c: c["start"])
    return cues


def timecode(seconds: float) -> str:
    total_ms = int(round(seconds * 1000))
    hours, rem = divmod(total_ms, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{ms:03d}"


def normalised(text: str) -> list[str]:
    return [t.casefold() for t in WORD_RE.findall(text)]


def build_edl(cues: list[dict], floor: float) -> dict:
    decisions: list[dict] = []
    breath = 0.15  # keep this much silence on each side of a gap trim

    for prev, nxt in zip(cues, cues[1:]):
        gap = nxt["start"] - prev["end"]
        if gap > floor:
            cut_start = prev["end"] + breath
            cut_end = nxt["start"] - breath
            saved = max(0.0, cut_end - cut_start)
            if saved > 0:
                decisions.append({
                    "type": "gap_trim",
                    "at": timecode(prev["end"]),
                    "cut_from": timecode(cut_start),
                    "cut_to": timecode(cut_end),
                    "gap_seconds": round(gap, 2),
                    "saves_seconds": round(saved, 2),
                    "detail": f"trim middle of {gap:.2f}s gap, keeping a breath each side",
                })

    for cue in cues:
        tokens = normalised(cue["text"])
        joined = " ".join(tokens)
        if tokens and (joined in FILLERS or all(t in FILLERS for t in tokens)):
            decisions.append({
                "type": "filler_cue",
                "at": timecode(cue["start"]),
                "cut_from": timecode(cue["start"]),
                "cut_to": timecode(cue["end"]),
                "saves_seconds": round(cue["end"] - cue["start"], 2),
                "detail": f"filler-only cue: {cue['text']!r}",
            })

    for prev, nxt in zip(cues, cues[1:]):
        a, b = normalised(prev["text"]), normalised(nxt["text"])
        if not a or not b:
            continue
        set_a, set_b = set(a), set(b)
        jaccard = len(set_a & set_b) / len(set_a | set_b)
        restarted = a == b or (len(a) < len(b) and b[:len(a)] == a) or jaccard >= 0.8
        if restarted and len(a) >= 2:
            decisions.append({
                "type": "repeated_or_restarted",
                "at": timecode(prev["start"]),
                "cut_from": timecode(prev["start"]),
                "cut_to": timecode(prev["end"]),
                "saves_seconds": round(prev["end"] - prev["start"], 2),
                "detail": f"earlier take {prev['text']!r} repeats into {nxt['text']!r}; "
                          "consider cutting the earlier one",
            })

    decisions.sort(key=lambda d: d["cut_from"])
    return {
        "tool": "deadair",
        "note": "Suggestions only - listen before cutting; pauses can be intentional.",
        "cues": len(cues),
        "floor_seconds": floor,
        "decisions": decisions,
        "estimated_speech_time_saved_seconds": round(
            sum(d["saves_seconds"] for d in decisions), 2),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="SRT or VTT transcript")
    parser.add_argument("--floor", type=float, default=0.4,
                        help="only flag gaps longer than this many seconds (default 0.4)")
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    args = parser.parse_args(argv)
    if args.floor < 0:
        parser.exit(2, "error: --floor must be 0 or more\n")

    try:
        cues = parse_cues(args.file)
    except OSError as exc:
        parser.exit(2, f"error: cannot read {args.file}: {exc}\n")
    if not cues:
        parser.exit(2, f"error: no SRT/VTT cues found in {args.file}\n")

    payload = build_edl(cues, args.floor)
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"Edit decision list ({payload['cues']} cues, gap floor {args.floor}s; "
              "suggestions only)")
        for d in payload["decisions"]:
            print(f"{d['cut_from']} -> {d['cut_to']}  [{d['type']}]  {d['detail']} "
                  f"(saves ~{d['saves_seconds']}s)")
        if not payload["decisions"]:
            print("no cuts suggested")
        print(f"estimated speech time saved: "
              f"{payload['estimated_speech_time_saved_seconds']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
