#!/usr/bin/env python3
"""Draft YouTube chapters from an SRT/VTT transcript.

Boundaries are picked at large pauses where the vocabulary shifts,
then validated against YouTube's chapter rules: the first chapter
starts at 00:00, there are at least 3 chapters, and each chapter is
at least 10 seconds long. Draft titles come from each segment's most
frequent topic words - rename them before publishing.

Examples:
    python3 chapters.py transcript.srt
    python3 chapters.py transcript.vtt --target 6 --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "of", "to", "in", "on", "at",
    "is", "it", "this", "that", "with", "for", "you", "we", "i", "they",
    "he", "she", "was", "are", "be", "as", "by", "so", "then", "now",
    "এবং", "এর", "একটি", "হলো", "আর", "করে", "থেকে", "জন্য", "এই", "সে",
}
WORD_RE = re.compile(r"[^\W_]+", re.UNICODE)
CUE_RE = re.compile(
    r"(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{1,3})\s*-->\s*"
    r"(?:(\d{1,2}):)?(\d{1,2}):(\d{2})[,.](\d{1,3})[^\n]*\n(.*?)(?=\n\s*\n|\Z)",
    re.DOTALL,
)
MIN_CHAPTER_SECONDS = 10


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


def stamp(seconds: float) -> str:
    total = int(seconds)
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def topic_words(cues: list[dict]) -> set[str]:
    words: set[str] = set()
    for cue in cues:
        words.update(t.casefold() for t in WORD_RE.findall(cue["text"])
                     if t.casefold() not in STOPWORDS and len(t) > 2)
    return words


def draft_title(cues: list[dict], index: int) -> str:
    counts: Counter[str] = Counter()
    for cue in cues:
        counts.update(t.casefold() for t in WORD_RE.findall(cue["text"])
                      if t.casefold() not in STOPWORDS and len(t) > 2)
    top = [word for word, _ in counts.most_common(3)]
    if not top:
        return f"Part {index + 1}"
    # Title-case Latin words; leave Bengali (no case) untouched.
    return " ".join(w.capitalize() if w.isascii() else w for w in top)


def pick_boundaries(cues: list[dict], target: int, total_end: float) -> list[float]:
    wanted = max(0, target - 1)
    if wanted == 0:
        return []
    candidates: list[tuple[float, float]] = []  # (score, start_seconds)
    for i in range(1, len(cues)):
        start = cues[i]["start"]
        if start < MIN_CHAPTER_SECONDS or total_end - start < MIN_CHAPTER_SECONDS:
            continue
        gap = max(0.0, start - cues[i - 1]["end"])
        before = topic_words([c for c in cues if start - 30 <= c["start"] < start])
        after = topic_words([c for c in cues if start <= c["start"] < start + 30])
        union = before | after
        shift = 1 - (len(before & after) / len(union)) if union else 0.0
        candidates.append((shift + min(gap, 3.0) / 3.0, start))

    chosen: list[float] = []
    for _score, start in sorted(candidates, reverse=True):
        if len(chosen) >= wanted:
            break
        if all(abs(start - picked) >= MIN_CHAPTER_SECONDS for picked in chosen):
            chosen.append(start)

    # Fall back to evenly spaced cue starts if pauses/shifts were scarce.
    if len(chosen) < wanted:
        for step in range(1, target):
            ideal = total_end * step / target
            nearest = min((c["start"] for c in cues[1:]),
                          key=lambda s: abs(s - ideal), default=None)
            if nearest is None:
                break
            if (nearest >= MIN_CHAPTER_SECONDS
                    and total_end - nearest >= MIN_CHAPTER_SECONDS
                    and all(abs(nearest - p) >= MIN_CHAPTER_SECONDS for p in chosen)):
                chosen.append(nearest)
            if len(chosen) >= wanted:
                break
    return sorted(chosen)


def build_chapters(cues: list[dict], target: int) -> dict:
    total_end = cues[-1]["end"]
    starts = [0.0] + pick_boundaries(cues, target, total_end)
    chapters = []
    for i, start in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else total_end
        segment = [c for c in cues if start <= c["start"] < end] or cues[:1]
        chapters.append({
            "timestamp": stamp(start),
            "start_seconds": round(start, 1),
            "length_seconds": round(end - start, 1),
            "draft_title": draft_title(segment, i),
        })

    issues: list[str] = []
    if not chapters or chapters[0]["start_seconds"] != 0:
        issues.append("first chapter must start at 00:00")
    if len(chapters) < 3:
        issues.append(f"only {len(chapters)} chapter(s); YouTube needs at least 3")
    for chapter in chapters:
        if chapter["length_seconds"] < MIN_CHAPTER_SECONDS:
            issues.append(
                f"chapter at {chapter['timestamp']} is {chapter['length_seconds']}s; "
                f"each chapter must be at least {MIN_CHAPTER_SECONDS}s")
    return {
        "tool": "chapters",
        "note": "Draft titles from topic words - rename before publishing.",
        "target_chapters": target,
        "video_length_seconds": round(total_end, 1),
        "chapters": chapters,
        "valid": not issues,
        "issues": issues,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="SRT or VTT transcript")
    parser.add_argument("--target", type=int, default=8,
                        help="target number of chapters (default 8)")
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    args = parser.parse_args(argv)
    if args.target < 1:
        parser.exit(2, "error: --target must be at least 1\n")

    try:
        cues = parse_cues(args.file)
    except OSError as exc:
        parser.exit(2, f"error: cannot read {args.file}: {exc}\n")
    if not cues:
        parser.exit(2, f"error: no SRT/VTT cues found in {args.file}\n")

    payload = build_chapters(cues, args.target)
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for chapter in payload["chapters"]:
            print(f"{chapter['timestamp']} {chapter['draft_title']}")
        if payload["valid"]:
            print("\nvalid: meets YouTube chapter rules "
                  "(first at 00:00, at least 3, each at least 10s)")
        else:
            print("\nINVALID chapters:")
            for issue in payload["issues"]:
                print(f"- {issue}")
    return 0 if payload["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
