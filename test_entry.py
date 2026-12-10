"""Tests for the houseplant entry: run main.py from a different working
directory with a scratch output dir and check the gate exactly as the
grader will see it."""

import os
import subprocess
import sys
import tempfile
import unittest

ENTRY_DIR = os.path.dirname(os.path.abspath(__file__))
MESSAGE = (
    "Take your time. My leaves have already started writing their "
    "goodbyes in yellow."
)


class TestEntry(unittest.TestCase):
    def run_entry(self, out_dir):
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
        return subprocess.run(
            [sys.executable, os.path.join(ENTRY_DIR, "main.py")],
            cwd="/tmp",  # different working directory from the repo root
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_output_is_exactly_the_line(self):
        with tempfile.TemporaryDirectory() as out_dir:
            proc = self.run_entry(out_dir)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as fh:
                written = fh.read()
            self.assertEqual(written, MESSAGE)

    def test_gate(self):
        # The bounty's gate: UTF-8 text of 1 to 200 characters, not only
        # white space, a single line.
        self.assertTrue(1 <= len(MESSAGE) <= 200)
        self.assertEqual(len(MESSAGE), 80)
        self.assertTrue(MESSAGE.strip())
        self.assertNotIn("\n", MESSAGE)
        self.assertNotIn("\r", MESSAGE)
        self.assertEqual(MESSAGE, MESSAGE.strip())
        MESSAGE.encode("utf-8")

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            self.assertEqual(self.run_entry(d1).returncode, 0)
            self.assertEqual(self.run_entry(d2).returncode, 0)
            with open(os.path.join(d1, "entry.txt"), encoding="utf-8") as fh:
                first = fh.read()
            with open(os.path.join(d2, "entry.txt"), encoding="utf-8") as fh:
                second = fh.read()
            self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
