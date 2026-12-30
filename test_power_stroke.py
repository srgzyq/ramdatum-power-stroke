"""Run with python3 -m unittest -v."""
import subprocess
import sys
import unittest
from pathlib import Path


def run(*args):
    script = Path(__file__).with_name("power_stroke.py")
    return subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True)


class StrokeTest(unittest.TestCase):
    def test_compare(self):
        r = run("--nominal", "8", "--early", "5", "--available", "12", "24")
        self.assertEqual(r.returncode, 0)
        self.assertIn("13 mm required | 12 mm available | short by 1 mm", r.stdout)
        self.assertIn("13 mm required | 24 mm available | nominal margin 11 mm", r.stdout)

    def test_earliest(self):
        r = run("--earliest", "8", "--available", "12")
        self.assertIn("nominal margin 4 mm", r.stdout)

    def test_exact_boundary(self):
        r = run("--nominal", "11.9", "--early", "0.1", "--available", "12")
        self.assertIn("at limit", r.stdout)

    def test_shift_counted_once(self):
        r = run("--earliest", "13", "--early", "5", "--available", "12")
        self.assertEqual(r.returncode, 2)

    def test_missing_shift(self):
        self.assertEqual(run("--nominal", "8", "--available", "12").returncode, 2)

    def test_invalid_distances(self):
        for x in ("-1", "NaN", "inf", "5mm", "0", "0.0000001"):
            with self.subTest(value=x):
                self.assertEqual(run("--earliest", "13", "--available", x).returncode, 2)


if __name__ == "__main__":
    unittest.main()
