"""Runs check_report.py on small reports. Usage: python test/test_check_report.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "check_report.py"
SECRET = "not-a-real-password"
HEADER = "# Expected\n\n## Required findings\n\n| # | ID | Finding | File:line | Module | Severity |\n|---|---|---|---|---|---|\n"
ROW = "| 1 | SEC-2 | SQL injection | `orders.php:13` | security | \U0001F534 Critical |\n"
SECRETS = f"\n## Secret values\n\n- `{SECRET}`\n"
FINDING = "**\U0001F534 [CRITICAL] SEC-2 SQL injection** [new]\nModule: security\nLocation: orders.php:13\nEvidence:\n    x\n"


class CheckReportTest(unittest.TestCase):
    def check(self, report, expected=HEADER + ROW + SECRETS):
        """Return (exit code, everything printed). A report of None is not written to disk."""
        with tempfile.TemporaryDirectory() as tmp:
            report_path, expected_path = Path(tmp) / "report.md", Path(tmp) / "EXPECTED.md"
            if report is not None:
                report_path.write_text(report, encoding="utf-8")
            expected_path.write_text(expected, encoding="utf-8")
            done = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPT), str(report_path), str(expected_path)],
                                  capture_output=True, encoding="utf-8")
        self.assertNotIn("Traceback", done.stderr)
        return done.returncode, done.stdout + done.stderr

    def test_complete_report_passes(self):
        code, out = self.check(FINDING)
        self.assertEqual(code, 0, out)
        self.assertIn("OK    SEC-2", out)

    def test_indonesian_location_label_passes(self):
        self.assertEqual(self.check(FINDING.replace("Location:", "Lokasi:"))[0], 0)

    def test_missing_finding_fails(self):
        code, out = self.check("No findings.\n")
        self.assertEqual(code, 1)
        self.assertIn("not found", out)

    def test_wrong_severity_fails(self):
        code, out = self.check(FINDING.replace("\U0001F534 [CRITICAL]", "\U0001F7E1 [MEDIUM]"))
        self.assertEqual(code, 1)
        self.assertIn("found as medium", out)

    def test_wrong_line_fails(self):
        self.assertEqual(self.check(FINDING.replace(":13", ":20"))[0], 1)

    def test_copied_secret_fails_without_printing_it(self):
        code, out = self.check(FINDING + SECRET)
        self.assertEqual(code, 1)
        self.assertIn("secret value(s) copied", out)
        self.assertNotIn(SECRET, out)

    def test_unreadable_table_fails(self):
        short_row = "| 1 | SEC-2 | SQL injection | `orders.php:13` |\n"
        for expected in (HEADER + ROW + short_row, HEADER, "# No table\n"):
            with self.subTest(expected=expected):
                self.assertEqual(self.check(FINDING, expected)[0], 1)

    def test_missing_report_is_explained(self):
        code, out = self.check(None)
        self.assertEqual(code, 1)
        self.assertIn("Report not found", out)


if __name__ == "__main__":
    unittest.main()
