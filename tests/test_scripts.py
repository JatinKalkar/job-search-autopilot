"""Tests for the helper scripts. Run with:  python3 -m unittest discover -s tests"""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "job-search-autopilot" / "scripts"
FIXTURE = ROOT / "tests" / "fixtures" / "tracker.csv"
sys.path.insert(0, str(SCRIPTS))

import sheet_colours  # noqa: E402
import tracker_dedupe  # noqa: E402


class TrackerDedupeTests(unittest.TestCase):
    def setUp(self):
        self.tracker = tracker_dedupe.Tracker(tracker_dedupe.load_rows(FIXTURE))

    def test_exact_duplicate_ignores_legal_suffix_and_case(self):
        res = self.tracker.check("ACME STUDIOS", "content lead")
        self.assertEqual(res["verdict"], "duplicate")
        self.assertEqual(res["matches"][0]["row"], 2)

    def test_bracketed_note_in_company_is_ignored(self):
        res = self.tracker.check("Northwind", "Sr. Creative Strategist")
        self.assertEqual(res["verdict"], "duplicate")

    def test_other_grade_is_similar(self):
        res = self.tracker.check("Blue Harbour Media", "Senior Video Producer")
        self.assertEqual(res["verdict"], "similar")

    def test_same_company_different_role(self):
        res = self.tracker.check("Acme Studios", "Motion Designer")
        self.assertEqual(res["verdict"], "same-company")

    def test_new(self):
        self.assertEqual(self.tracker.check("Zenith Labs", "Head of Content")["verdict"], "new")

    def test_stats(self):
        stats = self.tracker.stats(recent=2)
        self.assertEqual(stats["data_rows"], 4)
        self.assertEqual(stats["by_status"]["Applied"], 1)
        self.assertEqual(stats["rows_per_recent_date"]["2026-12-20"], 2)
        self.assertEqual([r["row"] for r in stats["last_rows"]], [4, 5])

    def test_hyperlink_formula_is_read_as_label(self):
        rows = [["Company", "Role"], ["Acme", '=HYPERLINK("https://x.example/1","Brand Manager")']]
        tracker = tracker_dedupe.Tracker(rows)
        self.assertEqual(tracker.check("Acme", "Brand Manager")["verdict"], "duplicate")


class SheetColoursTests(unittest.TestCase):
    palette = sheet_colours.DEFAULT_PALETTE

    def test_indexes_are_zero_based_end_exclusive(self):
        reqs = sheet_colours.build_requests(7, "'Tab'!A606:J606", ["International"], [], self.palette)
        rng = reqs[0]["repeatCell"]["range"]
        self.assertEqual((rng["startRowIndex"], rng["endRowIndex"]), (605, 606))
        self.assertEqual((rng["startColumnIndex"], rng["endColumnIndex"]), (0, 10))

    def test_runs_are_merged_and_national_is_skipped(self):
        reqs = sheet_colours.build_requests(
            7, "'Tab'!A10:J13", ["International", "International", "National", "Government Tender"],
            [], self.palette)
        ranges = [(r["repeatCell"]["range"]["startRowIndex"], r["repeatCell"]["range"]["endRowIndex"]) for r in reqs]
        self.assertEqual(ranges, [(9, 11), (12, 13)])

    def test_declined_overrides_category(self):
        reqs = sheet_colours.build_requests(7, "Sheet1!A2:J2", ["International"], ["Declined"], self.palette)
        colour = reqs[0]["repeatCell"]["cell"]["userEnteredFormat"]["backgroundColor"]
        self.assertEqual(colour, {"red": 0.96, "green": 0.60, "blue": 0.60})

    def test_row_count_mismatch_is_an_error(self):
        with self.assertRaises(SystemExit):
            sheet_colours.build_requests(7, "'Tab'!A1:J3", ["National", "International"], [], self.palette)

    def test_cli_prints_requests_json(self):
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            sheet_colours.main(["--sheet-id", "1", "--updated-range", "'T'!A5:J5", "--status", "Declined"])
        self.assertEqual(len(json.loads(buf.getvalue())["requests"]), 1)


if __name__ == "__main__":
    unittest.main()
