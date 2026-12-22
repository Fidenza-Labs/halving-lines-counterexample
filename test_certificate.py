"""Cross-check the two exact counters, manuscript tables and side lists."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import unittest
from unittest.mock import patch

import dual
import verify


HERE = Path(__file__).resolve().parent


class CertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.points = dual.read_points()
        cls.tex = (HERE / "main.tex").read_text(encoding="utf-8")

    def test_coordinates(self):
        self.assertEqual(self.points, [verify.A, verify.B])
        # Each printed table row contains two blocks of five integers.
        rows = []
        for line in self.tex.splitlines():
            if re.match(r"^\s*\d+\s*&", line):
                row = list(map(int, re.findall(r"-?\d+", line)))
                self.assertEqual(len(row), 10)
                rows.extend((row[:5], row[5:]))
        expected = [[i, *a, *b] for i, (a, b) in enumerate(zip(*self.points), 1)]
        self.assertEqual(sorted(rows), expected)

    def test_counts_and_sides(self):
        for name, points, expected in zip("AB", self.points, [(2, 9726, 69), (74, 9758, 70)]):
            with self.subTest(drawing=name):
                direct = verify.check(points)
                sweep = dual.sweep(points)
                self.assertEqual((direct["minimum"], direct["crossings"],
                                  len(direct["halving"])), expected)
                self.assertEqual(sweep["convex"], direct["crossings"])
                self.assertEqual(sweep["halving"], direct["halving"])
                self.assertEqual(sweep["profile"], direct["profile"])
                row, = [line for line in self.tex.splitlines()
                        if line.startswith("$e_s(" + name + ")$")]
                self.assertEqual(list(map(int, re.findall(r"\d+", row))), direct["profile"])

    def test_transcript(self):
        output = StringIO()
        with patch("sys.argv", ["verify.py", "--pairs"]), redirect_stdout(output):
            verify.main()
        expected = (HERE / "halving-pairs.txt").read_text(encoding="utf-8")
        self.assertEqual(output.getvalue(), expected)

    def test_reject_collinear_points(self):
        points = list(self.points[1])
        points[2] = (5000, 5000)  # On the line through B1 and B29.
        for counter in (verify.check, dual.sweep):
            with self.assertRaises(ValueError):
                counter(points)


if __name__ == "__main__":
    unittest.main()
