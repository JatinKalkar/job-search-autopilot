"""Tests for the 1.3.0 dedupe changes. Run with:  python3 -m unittest discover -s tests"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "job-search-autopilot" / "scripts"))

import tracker_dedupe  # noqa: E402

HEADER = ["Company", "Role", "Category", "Status"]


def check(rows, company, role):
    return tracker_dedupe.Tracker([HEADER] + rows).check(company, role)


class ActionTests(unittest.TestCase):
    def action(self, *statuses):
        rows = [["Acme", "Content Lead", "National", s] for s in statuses]
        return check(rows, "Acme", "Content Lead")["action"]

    def test_actions(self):
        self.assertEqual(self.action("Applied"), "skip")
        self.assertEqual(self.action("Declined"), "skip")
        self.assertEqual(self.action(""), "skip")
        self.assertEqual(self.action("In progress"), "resume")
        self.assertEqual(self.action("Not applied", "In progress"), "resume")
        self.assertEqual(self.action("Not applied"), "retry")

    def test_interview_row_after_applied_is_still_skipped(self):
        self.assertEqual(self.action("Applied", "In progress"), "skip")

    def test_new_and_other_role_can_apply(self):
        rows = [["Acme", "Content Lead", "National", "Applied"]]
        self.assertEqual(check(rows, "Zenith", "Content Lead")["action"], "apply")
        self.assertEqual(check(rows, "Acme", "Motion Designer")["action"], "apply")


class HiddenEmployerTests(unittest.TestCase):
    def test_different_confidential_employers_are_not_duplicates(self):
        rows = [["Confidential (via Alpha HR)", "Brand Manager", "National", "Applied"]]
        self.assertEqual(check(rows, "Confidential (via Beta HR)", "Brand Manager")["verdict"], "new")
        self.assertEqual(check(rows, "Confidential (via Alpha HR)", "Brand Manager")["verdict"], "duplicate")

    def test_recruiter_clients_are_compared(self):
        rows = [["Smith Search (client: Alpha Foods)", "Content Lead", "National", "Applied"]]
        self.assertEqual(check(rows, "Smith Search (client: Beta Motors)", "Content Lead")["verdict"], "new")
        self.assertEqual(check(rows, "Smith Search (client: Alpha Foods Ltd)", "Content Lead")["verdict"], "duplicate")


class AnyAlphabetTests(unittest.TestCase):
    def test_non_latin_titles_are_matched(self):
        for company, role in [("शिक्षा विद्यालय", "गणित शिक्षक"), ("شركة النور", "مدير المحتوى"),
                              ("株式会社サクラ", "看護師"), ("Clínica São José", "Técnico de Enfermagem")]:
            rows = [[company, role, "National", "Applied"]]
            self.assertEqual(check(rows, company, role)["action"], "skip", company)

    def test_different_non_latin_roles_are_not_duplicates(self):
        rows = [["شركة النور", "مدير المحتوى", "National", "Applied"]]
        self.assertEqual(check(rows, "شركة النور", "محاسب")["action"], "apply")


if __name__ == "__main__":
    unittest.main()
