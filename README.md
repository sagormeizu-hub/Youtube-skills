# YouTube Skills — YouTube Viral Engine v3

Master orchestrator plus seventeen synchronized specialist AI skills that run a YouTube channel end to end:
keyword research with evidence, outliers ranked by how far each video
beat its own channel, scripts off 24 hook formulas with the hook
scored before you record, title and thumbnail linted as one pairing,
a retention reader that finds the exact second viewers leave, a
Shorts cutter, comment triage, a week plan sized to real hours, and
a channel audit that ends in one fix instead of twenty.

Built for two real channels — **The Wild Instinct Doc** (English
wildlife documentaries for a USA audience) and Bengali
cartoon/moral-story videos — and adaptable to any channel through
one profile file. Free, MIT. Nothing publishes itself: every skill
ends at a gate, **ship it, or change it?**

## Master + seventeen specialist skills

| Skill | What it does |
|---|---|
| `youtube-viral-engine` | Master orchestrator: routes work, scores the package /100, decides |
| `yt-keywords` | Professional keyword research: demand, competition, intent, one primary keyword |
| `yt-viral` | What is working in the niche, ranked by multiple over each channel's own median |
| `yt-script` | One idea into a script: five hooks off 24 formulas, scored, retention beats marked |
| `yt-package` | Title + thumbnail as one pairing, linted for truncation, duplication, vagueness |
| `yt-edit` | Transcript into an edit decision list: dead air, filler, retakes, timecoded |
| `yt-chapters` | Chapters from a transcript, validated against YouTube's rendering rules |
| `yt-retention` | Retention export read properly: hook leak, cliffs, slide, one fix |
| `yt-shorts` | The self-contained Shorts hiding inside a long video, new first lines written |
| `yt-seo` | Description, honest tags, and the three search queries the video should win |
| `yt-comment` | Comments triaged into four piles, replies in the creator's voice, pin chosen |
| `yt-plan` | A week that fits real hours: one anchor, one cheap one, three Shorts |
| `yt-audit` | Whole channel audited, ending in ONE fix |
| `yt-growth` | Growth strategy: surfaces, topical clusters, session chains, one-variable experiments |
| `yt-competitor` | Rival outlier patterns and topic gaps worth owning — patterns, never copies |
| `yt-channel` | Channel page optimisation: banner safe area, About, trailer, playlist sections |
| `yt-community` | Community posts and polls, audience mining, voice learning loop |
| `yt-production` | High-resolution picture, -14 LUFS sound, captions, pre-upload QC gate |

## The nine tools

Stdlib-only Python 3, no dependencies, JSON output with `--json`,
Bengali/UTF-8 safe:

```bash
python3 skills/yt-script/tools/hookscore.py --hook "one line"
python3 skills/yt-package/tools/title_lint.py --title "..." --thumb "NO ESCAPE"
python3 skills/yt-viral/tools/outlier.py collected.json --min 2.0
python3 skills/yt-retention/tools/retention.py retention.csv --duration 300
python3 skills/yt-edit/tools/deadair.py transcript.srt
python3 skills/yt-chapters/tools/chapters.py transcript.srt --target 8
python3 skills/yt-package/tools/thumbcheck.py thumbnail.jpg
python3 skills/yt-seo/tools/seo_lint.py description.txt --keyword "bald eagle hunting"
python3 skills/yt-production/tools/loudness.py video.mp4
python3 -m unittest discover -s tests -v
```

## Install

**Muse:** the master skill lives at `SKILL.md` (also
`skills/youtube-viral-engine/SKILL.md`); specialist skills are in
`skills/yt-*/SKILL.md`. Point your agent at this repo and ask it to
install the pack, or copy the folders into your custom-skills
directory.

**Claude Code / other agents:** copy `skills/yt-*` into your skills
directory, then fill in `templates/channel-profile.md` — every skill
reads it. Ten minutes there is worth more than any prompt, because a
script has to be sayable out loud in the creator's own voice.

## How a video flows

Strategy (`yt-growth` + `yt-competitor`) → research (`yt-viral` +
`yt-keywords`) → package (`yt-package`) → intro hook + script
(`yt-script`) → scorecard /100 → produce with QC (`yt-production`)
→ upload package (`yt-seo` + `yt-chapters`) → measure
(`yt-retention`, metrics matrix, experiment log) → compound
(`yt-shorts`, `yt-comment`, `yt-community`, `yt-channel`, `yt-plan`).
Full diagram: `docs/workflow.md`. Metrics and decision rules:
`docs/metrics-matrix.md`. Worked example:
`examples/wild-instinct-eagle-package.md`.

## The fine print

- **No viral guarantee.** Scores are heuristics that separate weak
  packaging from strong packaging. A high score is not a promise.
- **Nothing invents a number.** Figures carry source and date, or
  the line is written without them.
- **Tags barely matter** and this pack says so instead of selling a
  tag generator.
- **Research reads, it does not scrape.** Public listings and
  connected analytics only; never the creator's credentials.
- **Honest packaging.** Title, thumbnail, and hook promise only what
  the video delivers; signature shots are verified before they are
  promised.

## Credits and licence

Modelled on three MIT-licensed packs —
[Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill),
[sergebulaev/youtube-skills](https://github.com/sergebulaev/youtube-skills),
and [deeployCO/youtube-seo-skills](https://github.com/deeployCO/youtube-seo-skills);
all text and code here were written fresh and adapted — see
`NOTICE.md`. MIT License: use it, change it, ship it.
