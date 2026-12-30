#!/usr/bin/env python3
"""Lint a YouTube description + tags block before pasting it in.

Checks the above-fold hook (first 150 characters), primary keyword
placement, chapter validity (0:00 first, at least 3, 10s apart),
hashtag count, description length, and total tag characters.
Heuristic hygiene only; it cannot measure demand.

Examples:
    python3 seo_lint.py description.txt --keyword "bald eagle hunting" \
        --tags "bald eagle,eagle hunting,wildlife documentary"
    python3 seo_lint.py description.txt --keyword "বাংলা কার্টুন গল্প" --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ABOVE_FOLD = 150
MAX_DESCRIPTION = 5000
MAX_TAG_CHARS = 500
CHAPTER_RE = re.compile(r"(?m)^\s*(?:(\d+):)?(\d{1,2}):(\d{2})\b[ \t]*(.*)$")
HASHTAG_RE = re.compile(r"#\w+", re.UNICODE)


def chapters(text: str) -> list[tuple[int, str]]:
    found = []
    for hours, minutes, seconds, label in CHAPTER_RE.findall(text):
        total = int(hours or 0) * 3600 + int(minutes) * 60 + int(seconds)
        found.append((total, label.strip()))
    return found


def lint(description: str, keyword: str, tags: str) -> dict:
    issues: list[str] = []
    above_fold = description[:ABOVE_FOLD]
    if keyword and keyword.casefold() not in above_fold.casefold():
        issues.append("primary keyword missing from the first 150 "
                      "characters (the part visible before 'Show more')")
    if len(description) > MAX_DESCRIPTION:
        issues.append(f"description is {len(description)} characters, "
                      f"over the {MAX_DESCRIPTION} limit")
    if len(description.strip()) < 300:
        issues.append("description under 300 characters; little room "
                      "for entities, chapters, and credits")
    chaps = chapters(description)
    if chaps:
        if chaps[0][0] != 0:
            issues.append("first chapter must start at 0:00 or chapters "
                          "do not render")
        if len(chaps) < 3:
            issues.append("fewer than 3 chapters; they will not render")
        for (prev, _), (cur, _) in zip(chaps, chaps[1:]):
            if cur - prev < 10:
                issues.append("chapters closer than 10 seconds apart")
                break
        if any(not label for _, label in chaps):
            issues.append("a chapter has no label")
    else:
        issues.append("no chapters found; Key Moments need 0:00-first "
                      "timestamped chapters")
    hashtags = HASHTAG_RE.findall(description)
    if len(hashtags) > 3:
        issues.append(f"{len(hashtags)} hashtags; keep at most 3 "
                      "meaningful ones")
    tag_list = [t.strip() for t in tags.split(",") if t.strip()]
    if tags and len(tags) > MAX_TAG_CHARS:
        issues.append(f"tags total {len(tags)} characters, over the "
                      f"{MAX_TAG_CHARS} limit")
    if keyword and tag_list and tag_list[0].casefold() != keyword.casefold():
        issues.append("first tag is not the exact primary keyword")
    return {
        "above_fold": above_fold,
        "description_chars": len(description),
        "chapters": [{"seconds": s, "label": label} for s, label in chaps],
        "hashtags": hashtags,
        "tag_count": len(tag_list),
        "issues": issues,
        "verdict": "pass" if not issues else "fix",
        "note": "Heuristic hygiene only; tags carry little ranking "
                "weight and this tool measures no demand.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("description", help="description text file")
    parser.add_argument("--keyword", default="", help="primary keyword")
    parser.add_argument("--tags", default="", help="comma-separated tags")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    path = Path(args.description)
    if not path.is_file():
        print(f"no such file: {path}", file=sys.stderr)
        return 2
    result = lint(path.read_text(encoding="utf-8"), args.keyword, args.tags)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"description {result['description_chars']} chars, "
              f"{len(result['chapters'])} chapters, "
              f"{result['tag_count']} tags -> {result['verdict'].upper()}")
        for issue in result["issues"]:
            print(f"  - {issue}")
    return 0 if result["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
