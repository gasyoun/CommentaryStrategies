"""CLI regression for the read-only address integrity check."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "derive_urn.py"
ADDRESS = "Rām. Sundara 5.1.1"
URN = "urn:cts:sanskritLit:ramayana:5.1.1"
COMMENT_ID = "ram/fixture/comment_5.1.1"


class DeriveUrnCheckTests(unittest.TestCase):
    def check_cli(self, row, expected_code):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scripts").mkdir()
            (root / "data").mkdir()
            script = root / "scripts" / SCRIPT.name
            shutil.copyfile(SCRIPT, script)
            fixture = root / "data" / "fixture_markup_50.json"
            original = (json.dumps([row], ensure_ascii=False) + "\n").encode("utf-8")
            fixture.write_bytes(original)

            run = subprocess.run(
                [sys.executable, "-B", str(script), "--check"],
                capture_output=True, text=True, encoding="utf-8", timeout=10,
            )

            self.assertEqual(fixture.read_bytes(), original)
            self.assertEqual(run.returncode, expected_code, run.stdout + run.stderr)
            if expected_code:
                self.assertIn(COMMENT_ID, run.stdout)
                self.assertIn(row["shloka_addr"], run.stdout)

    def test_matching_urn(self):
        self.check_cli(dict(comment_id=COMMENT_ID, shloka_addr=ADDRESS, urn=URN), 0)

    def test_stale_urn(self):
        self.check_cli(dict(comment_id=COMMENT_ID, shloka_addr=ADDRESS, urn=URN + "0"), 1)

    def test_missing_urn(self):
        self.check_cli(dict(comment_id=COMMENT_ID, shloka_addr=ADDRESS), 1)

    def test_invalid_address(self):
        self.check_cli(dict(comment_id=COMMENT_ID, shloka_addr="unparseable", urn=URN), 1)
