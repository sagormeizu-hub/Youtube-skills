"""Tests for the yt-* skill tools. Stdlib only; run from repo root:

    python3 -m unittest discover -s tests -v
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOKSCORE = ROOT / "skills/yt-script/tools/hookscore.py"
TITLE_LINT = ROOT / "skills/yt-package/tools/title_lint.py"
OUTLIER = ROOT / "skills/yt-viral/tools/outlier.py"
RETENTION = ROOT / "skills/yt-retention/tools/retention.py"
DEADAIR = ROOT / "skills/yt-edit/tools/deadair.py"
CHAPTERS = ROOT / "skills/yt-chapters/tools/chapters.py"
THUMBCHECK = ROOT / "skills/yt-package/tools/thumbcheck.py"
SEO_LINT = ROOT / "skills/yt-seo/tools/seo_lint.py"
LOUDNESS = ROOT / "skills/yt-production/tools/loudness.py"


def run(tool: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(tool), *args],
        capture_output=True, text=True, encoding="utf-8", timeout=30,
    )


def run_json(tool: Path, *args: str) -> dict:
    proc = run(tool, *args, "--json")
    assert proc.returncode in (0, 1), proc.stderr
    return json.loads(proc.stdout)


def srt(cues: list[tuple[float, float, str]]) -> str:
    def stamp(seconds: float) -> str:
        ms = int(round(seconds * 1000))
        h, rem = divmod(ms, 3_600_000)
        m, rem = divmod(rem, 60_000)
        s, ms = divmod(rem, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    blocks = [
        f"{i}\n{stamp(start)} --> {stamp(end)}\n{text}"
        for i, (start, end, text) in enumerate(cues, 1)
    ]
    return "\n\n".join(blocks) + "\n"


class TempFileMixin:
    def write_temp(self, name: str, content: str) -> str:
        handle = tempfile.NamedTemporaryFile(
            "w", suffix=name, encoding="utf-8", delete=False)
        handle.write(content)
        handle.close()
        self.addCleanup(Path(handle.name).unlink, missing_ok=True)
        return handle.name


class HookscoreTests(TempFileMixin, unittest.TestCase):
    def test_specific_hook_beats_intro_hook(self):
        payload = run_json(
            HOOKSCORE,
            "--hook", "Welcome everyone, subscribe and in this video we will talk",
            "--hook", "At 100 mph, the eagle gets one chance or it dies",
        )
        self.assertIn("heuristic", payload["note"].casefold())
        best, worst = payload["results"]
        self.assertIn("100 mph", best["hook"])
        self.assertGreater(best["score"], worst["score"])
        self.assertLess(worst["breakdown"]["penalty"], 0)

    def test_file_input_and_bengali_hook(self):
        path = self.write_temp(".txt", "সোনার চাবিটা পানিতে পড়তেই শিয়াল কেন হেসে উঠল?\n")
        payload = run_json(HOOKSCORE, path)
        result = payload["results"][0]
        self.assertGreater(result["breakdown"]["curiosity_gap"], 0)
        self.assertGreater(result["score"], 0)


class TitleLintTests(TempFileMixin, unittest.TestCase):
    def test_good_pairing_scores_high(self):
        payload = run_json(
            TITLE_LINT,
            "--title", "The Bald Eagle's 100 MPH Death Dive",
            "--thumb", "ONE CHANCE",
        )
        result = payload["results"][0]
        self.assertGreaterEqual(result["score"], 80)
        self.assertEqual(result["metrics"]["duplicated_words"], [])

    def test_long_shouting_duplicated_pairing_flagged(self):
        payload = run_json(
            TITLE_LINT,
            "--title", "AMAZING INCREDIBLE SHOCKING VIDEO YOU MUST WATCH RIGHT NOW TODAY",
            "--thumb", "AMAZING INCREDIBLE SHOCKING VIDEO WATCH NOW",
        )
        result = payload["results"][0]
        self.assertLess(result["score"], 60)
        self.assertTrue(result["metrics"]["truncates_desktop_55"])
        self.assertTrue(result["metrics"]["duplicated_words"])
        self.assertGreater(result["metrics"]["thumbnail_words"], 4)


class OutlierTests(TempFileMixin, unittest.TestCase):
    def test_ranks_by_own_channel_multiple_and_skips_small(self):
        videos = (
            [{"channel": "Wild", "title": f"v{i}", "views": v}
             for i, v in enumerate([100, 110, 90, 100, 1000])]
            + [{"channel": "Tiny", "title": "only", "views": 5000}]
        )
        path = self.write_temp(".json", json.dumps(videos))
        payload = run_json(OUTLIER, path)
        self.assertEqual(payload["outliers"][0]["views"], 1000)
        self.assertEqual(payload["outliers"][0]["multiple"], 10.0)
        self.assertEqual(payload["skipped_channels"][0]["channel"], "Tiny")

    def test_min_filter(self):
        videos = [{"channel": "Wild", "title": f"v{i}", "views": v}
                  for i, v in enumerate([100, 100, 100, 100, 250])]
        path = self.write_temp(".json", json.dumps(videos))
        payload = run_json(OUTLIER, path, "--min", "3")
        self.assertEqual(payload["outliers"], [])


class RetentionTests(TempFileMixin, unittest.TestCase):
    def test_percent_export_hook_leak_and_cliff(self):
        rows = ["Elapsed (%),Audience retention (%)"]
        rows += [f"{p},{r}" for p, r in
                 [(0, 100), (5, 80), (10, 70), (30, 65), (50, 40), (55, 39), (100, 30)]]
        path = self.write_temp(".csv", "\n".join(rows))
        payload = run_json(RETENTION, path, "--duration", "300")
        self.assertEqual(payload["hook_leak"]["loss_points"], 30.0)
        self.assertEqual(payload["biggest_cliffs"][0]["drop_points"], 25.0)
        self.assertEqual(payload["biggest_leak"]["type"], "hook_leak")

    def test_seconds_export_with_transcript_spoken_text(self):
        rows = ["Time (seconds),Retention (%)"]
        rows += [f"{t},{r}" for t, r in
                 [(0, 100), (15, 90), (30, 85), (60, 84), (75, 50), (120, 45)]]
        csv_path = self.write_temp(".csv", "\n".join(rows))
        srt_path = self.write_temp(
            ".srt", srt([(58, 74, "Now the long sponsor message begins")]))
        payload = run_json(RETENTION, csv_path, "--transcript", srt_path)
        cliff = payload["biggest_cliffs"][0]
        self.assertEqual(cliff["at"], "1:00")
        self.assertIn("sponsor", cliff["spoken"])


class DeadairTests(TempFileMixin, unittest.TestCase):
    def test_gap_and_filler_detected(self):
        path = self.write_temp(".srt", srt([
            (0, 2, "The eagle dives"),
            (5, 7, "toward the river"),
            (7.2, 8, "um"),
        ]))
        payload = run_json(DEADAIR, path)
        types = {d["type"] for d in payload["decisions"]}
        self.assertIn("gap_trim", types)
        self.assertIn("filler_cue", types)
        self.assertGreater(payload["estimated_speech_time_saved_seconds"], 2)

    def test_restarted_line_detected_and_floor_respected(self):
        path = self.write_temp(".srt", srt([
            (0, 2, "The eagle dives fast"),
            (2.2, 5, "The eagle dives fast toward the water"),
        ]))
        payload = run_json(DEADAIR, path, "--floor", "5")
        types = {d["type"] for d in payload["decisions"]}
        self.assertIn("repeated_or_restarted", types)
        self.assertNotIn("gap_trim", types)


class ChaptersTests(TempFileMixin, unittest.TestCase):
    def long_transcript(self) -> str:
        topics = [
            "eagle wings feathers sky", "river fish water splash",
            "forest trees shadow prey", "mountain wind storm clouds",
            "nest chicks feeding family", "sunset hunting final strike",
            "valley snow winter survival", "ocean waves coast flight",
        ]
        cues = []
        for i, topic in enumerate(topics):
            start = i * 20.0
            cues.append((start, start + 18, f"{topic} {topic}"))
        return self.write_temp(".srt", srt(cues))

    def test_valid_chapters_from_long_transcript(self):
        payload = run_json(CHAPTERS, self.long_transcript(), "--target", "4")
        self.assertTrue(payload["valid"], payload["issues"])
        self.assertEqual(payload["chapters"][0]["timestamp"], "00:00")
        self.assertGreaterEqual(len(payload["chapters"]), 3)
        self.assertTrue(all(c["length_seconds"] >= 10 for c in payload["chapters"]))

    def test_target_below_three_reported_invalid(self):
        proc = run(CHAPTERS, self.long_transcript(), "--target", "2", "--json")
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertFalse(payload["valid"])
        self.assertTrue(any("at least 3" in issue for issue in payload["issues"]))


class ThumbcheckTests(TempFileMixin, unittest.TestCase):
    def png(self, width, height):
        import struct
        header = (b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR"
                  + struct.pack(">II", width, height) + b"\x08\x02\x00\x00\x00")
        path = self.write_temp(".png", "")
        Path(path).write_bytes(header)
        return path

    def test_target_size_passes(self):
        payload = run_json(THUMBCHECK, self.png(1280, 720))
        self.assertEqual(payload["verdict"], "pass", payload["issues"])
        self.assertEqual((payload["width"], payload["height"]), (1280, 720))

    def test_wrong_size_flagged(self):
        proc = run(THUMBCHECK, self.png(640, 480), "--json")
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertTrue(any("dimensions" in i for i in payload["issues"]))


class SeoLintTests(TempFileMixin, unittest.TestCase):
    GOOD = ("Bald eagle hunting at 100 mph: one dive, one chance, or "
            "no dinner tonight. Watch the full hunt unfold.\n\n"
            "0:00 The dive\n0:30 The eyes\n1:11 The weapons\n"
            "2:46 The miss\n\nCredits and sources listed here. "
            + "Entity-rich summary of the hunt and habitat. " * 6
            + "\n#baldeagle #wildlife")

    def test_good_description_passes(self):
        path = self.write_temp(".txt", self.GOOD)
        payload = run_json(SEO_LINT, path, "--keyword", "bald eagle hunting",
                           "--tags", "bald eagle hunting,eagle dive")
        self.assertEqual(payload["verdict"], "pass", payload["issues"])
        self.assertEqual(len(payload["chapters"]), 4)

    def test_bad_description_flagged(self):
        path = self.write_temp(".txt", "watch this #a #b #c #d\n1:00 start")
        proc = run(SEO_LINT, path, "--keyword", "bald eagle hunting", "--json")
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        joined = " ".join(payload["issues"])
        self.assertIn("first 150", joined)
        self.assertIn("0:00", joined)


class LoudnessTests(TempFileMixin, unittest.TestCase):
    def stats(self, integrated, peak):
        return self.write_temp(".json", json.dumps(
            {"input_i": str(integrated), "input_tp": str(peak),
             "input_lra": "6.0"}))

    def test_on_target_passes(self):
        payload = run_json(LOUDNESS, "--from-json", self.stats(-14.2, -1.5))
        self.assertEqual(payload["verdict"], "pass", payload["issues"])

    def test_quiet_and_clipping_flagged(self):
        proc = run(LOUDNESS, "--from-json", self.stats(-21.0, -0.2), "--json")
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertEqual(len(payload["issues"]), 2)


if __name__ == "__main__":
    unittest.main()
