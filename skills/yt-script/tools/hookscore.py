#!/usr/bin/env python3
"""Score YouTube hook lines with a transparent heuristic panel.

This is a heuristic, not a predictor of views or retention. It rewards
specificity, curiosity, stakes, and brevity, and penalises slow intros
and unsupported hype.

Examples:
    python3 hookscore.py --hook "At 100 mph, the eagle gets one chance."
    python3 hookscore.py --hook "Why does it wait?" --hook "Welcome back!"
    python3 hookscore.py hooks.txt --title "The Eagle's 100 MPH Dive" --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CURIOSITY_WORDS = {
    "why", "how", "what", "secret", "nobody", "never", "until", "but",
    "hidden", "actually", "before", "after", "wait", "কেন", "কীভাবে",
    "কিভাবে", "রহস্য", "কেউ", "কখনো", "আগে", "পরে", "কিন্তু",
}
STAKES_WORDS = {
    "die", "dies", "dead", "death", "kill", "kills", "danger", "dangerous",
    "risk", "fail", "fails", "lose", "lost", "trap", "escape", "survive",
    "attack", "hunt", "hunter", "prey", "chance", "mistake", "wrong",
    "বিপদ", "মৃত্যু", "মারা", "বাঁচা", "বাঁচবে", "শিকার", "আক্রমণ", "সুযোগ", "ভুল",
}
INTRO_PHRASES = (
    "welcome", "subscribe", "in this video we will", "in today's video",
    "hello everyone", "hey guys", "স্বাগতম", "সাবস্ক্রাইব",
)
HYPE_WORDS = {
    "amazing", "incredible", "unbelievable", "shocking", "insane", "epic",
    "অবিশ্বাস্য", "দারুণ",
}
WORD_RE = re.compile(r"[^\W_]+(?:['’][^\W_]+)?", re.UNICODE)
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)?|[০-৯]+(?:[.,][০-৯]+)?")


def words(text: str) -> list[str]:
    return WORD_RE.findall(text)


def score_hook(hook: str, title: str | None = None) -> dict:
    hook = hook.strip()
    tokens = words(hook)
    lowered = [t.casefold() for t in tokens]
    notes: list[str] = []

    # Specificity (25): a concrete number and/or a named entity.
    specificity = 0
    if NUMBER_RE.search(hook):
        specificity += 15
    # Capitalised word that is not sentence-initial suggests a name.
    if any(t[:1].isupper() for t in tokens[1:]) or re.search(r"[\"“][^\"”]+[\"”]", hook):
        specificity += 10
    if specificity == 0:
        notes.append("add a number, name, place, or concrete object")

    # Curiosity gap (25): question form and/or open-loop language.
    curiosity = 0
    if "?" in hook or "？" in hook:
        curiosity += 12
    hits = [t for t in lowered if t in CURIOSITY_WORDS]
    curiosity += min(13, 7 * len(set(hits)))
    curiosity = min(25, curiosity)
    if curiosity < 10:
        notes.append("open a loop: a question, secret, or unfinished outcome")

    # Stakes (20).
    stake_hits = sorted({t for t in lowered if t in STAKES_WORDS})
    stakes = min(20, 10 * len(stake_hits))
    if stakes == 0:
        notes.append("state what can be lost, won, or go wrong")

    # Brevity (20): 6-16 words is the sweet spot for a spoken hook.
    n = len(tokens)
    if 6 <= n <= 16:
        brevity = 20
    elif 4 <= n <= 5 or 17 <= n <= 20:
        brevity = 14
    elif n == 3 or 21 <= n <= 25:
        brevity = 8
    else:
        brevity = 3
    if n > 16:
        notes.append(f"{n} words is long for an opening line; tighten it")
    elif n < 4:
        notes.append(f"{n} words may be too thin to set up stakes")

    # Title confirmation (10): does the hook echo the packaged promise?
    if title:
        title_words = {t.casefold() for t in words(title) if len(t) > 2}
        overlap = title_words & {t for t in lowered if len(t) > 2}
        title_confirmation = round(10 * min(1.0, len(overlap) / 2)) if title_words else 5
        if title_confirmation < 5:
            notes.append("hook barely echoes the title promise")
    else:
        title_confirmation = 5
        notes.append("title confirmation not assessed (no --title); neutral placeholder")

    # Penalties.
    penalty = 0
    low_text = hook.casefold()
    for phrase in INTRO_PHRASES:
        if phrase in low_text:
            penalty -= 15
            notes.append(f"intro phrase '{phrase}' delays the promise")
    penalty = max(penalty, -30)
    hype_hits = [t for t in lowered if t in HYPE_WORDS]
    if hype_hits and specificity == 0:
        hype_penalty = max(-15, -5 * len(set(hype_hits)))
        penalty += hype_penalty
        notes.append("vague hype without a specific fact to back it")

    breakdown = {
        "specificity": specificity,
        "curiosity_gap": curiosity,
        "stakes": stakes,
        "brevity": brevity,
        "title_confirmation": title_confirmation,
        "penalty": penalty,
    }
    total = max(0, min(100, sum(breakdown.values())))
    return {
        "hook": hook,
        "word_count": n,
        "score": total,
        "breakdown": breakdown,
        "notes": notes,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", nargs="?", help="UTF-8 text file, one hook per line")
    parser.add_argument("--hook", action="append", default=[], help="a hook line (repeatable)")
    parser.add_argument("--title", help="video title, to check hook/title confirmation")
    parser.add_argument("--json", action="store_true", help="machine-readable JSON output")
    args = parser.parse_args(argv)

    hooks = list(args.hook)
    if args.file:
        try:
            text = Path(args.file).read_text(encoding="utf-8")
        except OSError as exc:
            parser.exit(2, f"error: cannot read {args.file}: {exc}\n")
        hooks.extend(line.strip() for line in text.splitlines() if line.strip())
    if not hooks:
        parser.exit(2, "error: give at least one --hook or a file of hooks\n")

    results = sorted((score_hook(h, args.title) for h in hooks),
                     key=lambda r: r["score"], reverse=True)
    payload = {
        "tool": "hookscore",
        "note": "Heuristic score only - not a predictor of views or retention.",
        "results": results,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("Hook scores (heuristic only - not a predictor of views or retention)")
        for rank, r in enumerate(results, 1):
            b = r["breakdown"]
            print(f"\n{rank}. [{r['score']}/100] {r['hook']}")
            print(f"   specificity {b['specificity']}/25 | curiosity {b['curiosity_gap']}/25 | "
                  f"stakes {b['stakes']}/20 | brevity {b['brevity']}/20 | "
                  f"title-confirmation {b['title_confirmation']}/10 | penalty {b['penalty']}")
            for note in r["notes"]:
                print(f"   - {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
