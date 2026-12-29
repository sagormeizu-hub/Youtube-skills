#!/usr/bin/env python3
"""Lint a YouTube title + thumbnail-text pairing as one unit.

Heuristic checks only: truncation risk, shouting, vagueness, missing
specifics, thumbnail word count, and title/thumbnail duplication.

Examples:
    python3 title_lint.py --title "The Eagle's 100 MPH Death Dive" --thumb "ONE CHANCE"
    python3 title_lint.py titles.txt --thumb "100 MPH!" --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VAGUE_WORDS = {
    "amazing", "incredible", "unbelievable", "shocking", "insane", "epic",
    "awesome", "crazy", "best", "ultimate", "stuff", "things", "অবিশ্বাস্য",
}
STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "is", "it",
    "এবং", "এর", "একটি", "হলো",
}
WORD_RE = re.compile(r"[^\W_]+(?:['’][^\W_]+)?", re.UNICODE)
NUMBER_RE = re.compile(r"\d|[০-৯]")
DATE_RE = re.compile(
    r"\b(19|20)\d{2}\b|\b(january|february|march|april|may|june|july|august|"
    r"september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|oct|nov|dec)\b",
    re.IGNORECASE,
)


def words(text: str) -> list[str]:
    return WORD_RE.findall(text)


def lint(title: str, thumb: str | None = None) -> dict:
    title = title.strip()
    tokens = words(title)
    lowered = [t.casefold() for t in tokens]
    issues: list[str] = []
    score = 100

    length = len(title)
    if length > 55:
        score -= 20
        issues.append(f"title is {length} chars: truncates on desktop (~55) and mobile (~40)")
    elif length > 40:
        score -= 8
        issues.append(f"title is {length} chars: likely truncates on mobile (~40)")
    if length < 20:
        score -= 10
        issues.append(f"title is only {length} chars: probably too thin to carry a promise")

    caps_words = [t for t in tokens if len(t) > 2 and t.isupper()]
    if len(caps_words) > 1:
        score -= min(15, 5 * (len(caps_words) - 1))
        issues.append(f"{len(caps_words)} ALL-CAPS words reads as shouting: {', '.join(caps_words)}")

    has_number = bool(NUMBER_RE.search(title))
    has_date = bool(DATE_RE.search(title))
    has_name = any(t[:1].isupper() for t in tokens[1:])
    if not (has_number or has_date or has_name):
        score -= 10
        issues.append("no number, name, or date: add a concrete specific")

    vague = sorted({t for t in lowered if t in VAGUE_WORDS})
    if vague:
        score -= min(15, 5 * len(vague))
        issues.append(f"vague hype word(s): {', '.join(vague)} - replace with a fact")

    thumb_words: list[str] = []
    overlap: list[str] = []
    if thumb is not None:
        thumb_words = words(thumb)
        if len(thumb_words) > 4:
            score -= 15
            issues.append(f"thumbnail text is {len(thumb_words)} words (max 4 for mobile readability)")
        if not thumb_words:
            issues.append("thumbnail text is empty")
        title_content = {t for t in lowered if t not in STOPWORDS}
        thumb_content = {t.casefold() for t in thumb_words if t.casefold() not in STOPWORDS}
        overlap = sorted(title_content & thumb_content)
        if thumb_content and overlap:
            ratio = len(overlap) / len(thumb_content)
            score -= 20 if ratio > 0.5 else 10
            issues.append(
                "title/thumbnail duplication: " + ", ".join(overlap)
                + " - thumbnail should add intrigue, not repeat the title"
            )

    return {
        "title": title,
        "thumbnail_text": thumb,
        "score": max(0, min(100, score)),
        "metrics": {
            "title_chars": length,
            "title_words": len(tokens),
            "truncates_mobile_40": length > 40,
            "truncates_desktop_55": length > 55,
            "all_caps_words": caps_words,
            "has_number": has_number,
            "has_name": has_name,
            "has_date": has_date,
            "vague_words": vague,
            "thumbnail_words": len(thumb_words) if thumb is not None else None,
            "duplicated_words": overlap,
        },
        "issues": issues,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", nargs="?", help="UTF-8 text file, one title per line")
    parser.add_argument("--title", action="append", default=[], help="a title (repeatable)")
    parser.add_argument("--thumb", help="thumbnail text paired with the title(s)")
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    args = parser.parse_args(argv)

    titles = list(args.title)
    if args.file:
        try:
            text = Path(args.file).read_text(encoding="utf-8")
        except OSError as exc:
            parser.exit(2, f"error: cannot read {args.file}: {exc}\n")
        titles.extend(line.strip() for line in text.splitlines() if line.strip())
    if not titles:
        parser.exit(2, "error: give at least one --title or a file of titles\n")

    results = sorted((lint(t, args.thumb) for t in titles),
                     key=lambda r: r["score"], reverse=True)
    payload = {
        "tool": "title_lint",
        "note": "Heuristic lint only - not a predictor of CTR.",
        "results": results,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("Title + thumbnail lint (heuristic only - not a predictor of CTR)")
        for rank, r in enumerate(results, 1):
            print(f"\n{rank}. [{r['score']}/100] {r['title']}")
            if r["thumbnail_text"] is not None:
                print(f"   thumbnail: {r['thumbnail_text']!r} ({r['metrics']['thumbnail_words']} words)")
            print(f"   {r['metrics']['title_chars']} chars, {r['metrics']['title_words']} words")
            for issue in r["issues"] or ["no issues found"]:
                print(f"   - {issue}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
