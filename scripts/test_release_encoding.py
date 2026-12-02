"""Regression for release validation of UTF-8 repository sources."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ReleaseEncodingTests(unittest.TestCase):
    def test_release_validation_declares_text_encoding(self):
        result = subprocess.run(
            [sys.executable, "-B", "-X", "warn_default_encoding",
             "-W", "error::EncodingWarning", str(ROOT / "scripts/validate_release.py")],
            cwd=ROOT.parent, capture_output=True, encoding="utf-8", timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout),
                         {"tool": "timestamp-unit-audit", "valid": True, "errors": []})


if __name__ == "__main__":
    unittest.main()
