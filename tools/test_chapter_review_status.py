"""Tests for tools/chapter_review_status.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.chapter_review_status import (
    discover_chapters,
    lint_entries,
    main,
    parse_log,
)


class TestChapterReviewStatus(unittest.TestCase):
    def _make_repo(self, log_text: str, files: list[str]) -> tuple[Path, Path, Path]:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for rel in files:
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("title\n=====\n", encoding="utf-8")
        log_path = root / "notes" / "chapter-review-log.md"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text(log_text, encoding="utf-8")
        return root, root / "source", log_path

    def test_valid_log_passes_lint(self) -> None:
        log = """# Chapter review log

## Chapters

### `source/a.rst`
- **Last reviewed:** 2026-12-15
- **Kind:** default TDD
- **Checks:** by-end OK | checker OK | confidence 95
- **Decisions:** none
- **Open:** none

### `source/b.rst`
- **Last reviewed:** 2026-12-16
- **Kind:** continuation
- **Checks:** by-end OK | checker OK | confidence 95
- **Decisions:**
  - Keep quirk X.
- **Open:**
  - Follow up on Y.
"""
        root, source_dir, log_path = self._make_repo(
            log, ["source/a.rst", "source/b.rst", "source/c.rst", "source/code/code_a.rst"]
        )
        entries, parse_errors = parse_log(log_path)
        errors = lint_entries(entries, parse_errors, root)
        self.assertEqual(errors, [])
        self.assertEqual(len(entries), 2)
        self.assertFalse(entries[0].has_decisions)
        self.assertFalse(entries[0].has_open)
        self.assertTrue(entries[1].has_decisions)
        self.assertTrue(entries[1].has_open)

        chapters = discover_chapters(source_dir, root)
        self.assertEqual(chapters, ["source/a.rst", "source/b.rst", "source/c.rst"])
        self.assertEqual(
            main(["--root", str(root), "--log", str(log_path), "--source", str(source_dir), "--lint"]),
            0,
        )

    def test_catches_duplicates_order_missing_file_and_bad_heading(self) -> None:
        log = """# Chapter review log

## Chapters

### `source/b.rst`
- **Last reviewed:** 2026-12-15
- **Kind:** default TDD
- **Checks:** checker OK
- **Decisions:** none
- **Open:** none

### `source/a.rst`
- **Last reviewed:** 2026-12-16
- **Kind:** default TDD
- **Checks:** checker OK
- **Decisions:** none
- **Open:** none

### `source/a.rst`
- **Last reviewed:** 2026-12-17
- **Kind:** default TDD
- **Checks:** checker OK
- **Decisions:** none
- **Open:** none

### 2026-12-17 — `source/c.rst`
- **Last reviewed:** 2026-12-17
"""
        root, source_dir, log_path = self._make_repo(log, ["source/a.rst"])
        entries, parse_errors = parse_log(log_path)
        errors = lint_entries(entries, parse_errors, root)
        joined = "\n".join(errors)
        self.assertIn("non-canonical heading", joined)
        self.assertIn("out of alphabetical order", joined)
        self.assertIn("duplicate entry", joined)
        self.assertIn("does not exist on disk: source/b.rst", joined)
        self.assertEqual(
            main(["--root", str(root), "--log", str(log_path), "--source", str(source_dir), "--lint"]),
            1,
        )

    def test_catches_out_of_bounds_and_missing_explicit_line_refs(self) -> None:
        log = """# Chapter review log

## Chapters

### `source/a.rst`
- **Last reviewed:** 2026-12-26
- **Kind:** default TDD
- **Checks:** checker OK
- **Decisions:**
  - Valid ref `source/a.rst:2`.
  - Bad line `source/a.rst:L99`.
  - Missing file `source/missing.rst:1`.
- **Open:** none
"""
        root, source_dir, log_path = self._make_repo(log, ["source/a.rst"])
        entries, parse_errors = parse_log(log_path)
        errors = lint_entries(entries, parse_errors, root)
        joined = "\n".join(errors)
        self.assertIn("source/a.rst:L99 out of bounds", joined)
        self.assertIn("referenced file does not exist: source/missing.rst", joined)
        self.assertEqual(
            main(["--root", str(root), "--log", str(log_path), "--source", str(source_dir), "--lint"]),
            1,
        )


if __name__ == "__main__":
    unittest.main()
