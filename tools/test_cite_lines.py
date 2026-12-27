"""Tests for tools/cite_lines.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.cite_lines import format_line, grep_lines, main, select_range, verify_citation


class TestCiteLines(unittest.TestCase):
    def _write_sample(self) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = Path(tmp.name) / "sample.rst"
        p.write_text("alpha\nbeta\ngamma keyword arguments input\ndelta\n", encoding="utf-8")
        return p

    def test_select_range_and_bounds(self) -> None:
        lines = ["a", "b", "c"]
        self.assertEqual(select_range(lines, 2, 3), [(2, "b"), (3, "c")])
        with self.assertRaises(ValueError):
            select_range(lines, 0, 2)
        with self.assertRaises(ValueError):
            select_range(lines, 2, 4)

    def test_grep_lines_fixed_and_context(self) -> None:
        lines = ["alpha", "beta", "gamma", "delta"]
        self.assertEqual(grep_lines(lines, "gam", fixed=True), [(3, "gamma")])
        self.assertEqual(
            grep_lines(lines, "GAM", fixed=True, ignore_case=True, context=1),
            [(2, "beta"), (3, "gamma"), (4, "delta")],
        )
        self.assertEqual(grep_lines(lines, "missing", fixed=True), [])

    def test_verify_citation(self) -> None:
        p = self._write_sample()
        self.assertIsNone(verify_citation(p, 3, "keyword arguments input"))
        self.assertIn("mismatch", verify_citation(p, 2, "keyword arguments input") or "")
        self.assertIn("out of bounds", verify_citation(p, 99, "alpha") or "")
        self.assertIn("does not exist", verify_citation(p.parent / "nope.rst", 1, "a") or "")

    def test_format_line_link(self) -> None:
        p = self._write_sample()
        self.assertEqual(format_line(p, 2, "beta"), "L2  beta")
        self.assertEqual(
            format_line(p, 2, "beta", link=True),
            f"file://{p.resolve()}#L2  beta",
        )

    def test_cli_exit_codes(self) -> None:
        p = self._write_sample()
        self.assertEqual(main([str(p), "--lines", "1-2"]), 0)
        self.assertEqual(main([str(p), "--lines", "1-9"]), 1)
        self.assertEqual(main([str(p), "--grep", "keyword", "-F"]), 0)
        self.assertEqual(main([str(p), "--grep", "absent", "-F"]), 1)
        self.assertEqual(main([str(p), "--verify", "3", "keyword"]), 0)
        self.assertEqual(main([str(p), "--verify", "2", "keyword"]), 1)


if __name__ == "__main__":
    unittest.main()
