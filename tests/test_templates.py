"""The private-file templates must ship empty, and filled-in copies must be git-ignored."""

import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "skills" / "job-search-autopilot" / "templates"
PRIVATE = ["answer-bank.md", "job-search-carry-over.md", "job-application-drafts.md"]


class PrivateFiles(unittest.TestCase):
    def test_new_templates_have_no_data_rows(self):
        lines = (TEMPLATES / "job-search-carry-over.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(4, sum(line.startswith("|") for line in lines))  # two header + divider pairs

    @unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "needs a git checkout")
    def test_filled_copies_are_ignored_but_templates_are_not(self):
        def ignored(path):
            cmd = ["git", "-C", str(ROOT), "check-ignore", "-q", "--no-index", path]
            return subprocess.run(cmd).returncode == 0

        for name in PRIVATE:
            self.assertTrue(ignored(name), name)
            self.assertFalse(ignored(f"skills/job-search-autopilot/templates/{name}"), name)


if __name__ == "__main__":
    unittest.main()
