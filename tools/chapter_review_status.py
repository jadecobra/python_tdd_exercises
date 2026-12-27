"""Coverage reporter and linter for notes/chapter-review-log.md.

Generates on-demand Markdown coverage tables, lists unreviewed or stale chapters,
and validates canonical path headings, alphabetical order, disk existence, and
explicit `source/...:<line>` references.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

_CHAPTERS_HEADER = "## Chapters"
_HEADING_RE = re.compile(r"^### `([^`]+)`$")
_DATE_RE = re.compile(r"^- \*\*Last reviewed:\*\* (\d{4}-\d{2}-\d{2})$", re.M)
_KIND_RE = re.compile(r"^- \*\*Kind:\*\* (.+)$", re.M)
_CHECKS_RE = re.compile(r"^- \*\*Checks:\*\* (.+)$", re.M)
_OPEN_NONE_RE = re.compile(r"^- \*\*Open:\*\* none\s*$", re.M)
_DECISIONS_NONE_RE = re.compile(r"^- \*\*Decisions:\*\* none\s*$", re.M)
_EXPLICIT_LINE_REF_RE = re.compile(r"`?((?:source/[^\s`:]+)):L?(\d+)`?")


@dataclass(frozen=True)
class ChapterEntry:
    path: str
    last_reviewed: str
    kind: str
    checks: str
    has_decisions: bool
    has_open: bool
    line_no: int
    body: str = ""


def parse_log(log_path: Path) -> tuple[list[ChapterEntry], list[str]]:
    """Parse ## Chapters entries and collect structural lint errors."""
    text = log_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    start_idx = None
    for idx, line in enumerate(lines):
        if line.strip() == _CHAPTERS_HEADER:
            start_idx = idx + 1
            break

    if start_idx is None:
        return [], [f"missing '{_CHAPTERS_HEADER}' section in {log_path}"]

    entries: list[ChapterEntry] = []
    errors: list[str] = []

    section_starts: list[int] = [
        idx for idx in range(start_idx, len(lines)) if lines[idx].startswith("### ")
    ]

    for pos, sec_start in enumerate(section_starts):
        sec_end = (
            section_starts[pos + 1] if pos + 1 < len(section_starts) else len(lines)
        )
        heading = lines[sec_start].strip()
        line_no = sec_start + 1
        m = _HEADING_RE.match(heading)
        if not m:
            errors.append(
                f"line {line_no}: non-canonical heading {heading!r} "
                "(expected '### `source/.../file.rst`')"
            )
            continue

        path = m.group(1)
        if not path.startswith("source/") or not path.endswith(".rst"):
            errors.append(
                f"line {line_no}: path {path!r} must start with 'source/' and end with '.rst'"
            )

        body = "\n".join(lines[sec_start + 1 : sec_end])
        date_m = _DATE_RE.search(body)
        if not date_m:
            errors.append(
                f"line {line_no}: missing or invalid '- **Last reviewed:** YYYY-MM-DD' for {path}"
            )
            last_reviewed = ""
        else:
            last_reviewed = date_m.group(1)

        kind_m = _KIND_RE.search(body)
        checks_m = _CHECKS_RE.search(body)

        entries.append(
            ChapterEntry(
                path=path,
                last_reviewed=last_reviewed,
                kind=kind_m.group(1).strip() if kind_m else "",
                checks=checks_m.group(1).strip() if checks_m else "",
                has_decisions=not bool(_DECISIONS_NONE_RE.search(body)),
                has_open=not bool(_OPEN_NONE_RE.search(body)),
                line_no=line_no,
                body=body,
            )
        )

    return entries, errors


def lint_entries(
    entries: list[ChapterEntry],
    parse_errors: list[str],
    repo_root: Path,
) -> list[str]:
    """Validate uniqueness, alphabetical order, and disk existence."""
    errors = list(parse_errors)
    seen: dict[str, int] = {}
    prev_path: str | None = None

    for entry in entries:
        if entry.path in seen:
            errors.append(
                f"line {entry.line_no}: duplicate entry for {entry.path} "
                f"(first seen at line {seen[entry.path]})"
            )
        else:
            seen[entry.path] = entry.line_no

        if prev_path is not None and entry.path < prev_path:
            errors.append(
                f"line {entry.line_no}: out of alphabetical order "
                f"({entry.path} after {prev_path})"
            )
        prev_path = entry.path

        if not (repo_root / entry.path).exists():
            errors.append(
                f"line {entry.line_no}: file does not exist on disk: {entry.path}"
            )
            continue

        line_count_cache: dict[Path, list[str]] = {}

        def _get_lines(target: Path) -> list[str]:
            if target not in line_count_cache:
                line_count_cache[target] = target.read_text(encoding="utf-8").splitlines()
            return line_count_cache[target]

        for offset, raw_line in enumerate(entry.body.splitlines(), start=1):
            log_line = entry.line_no + offset
            for m in _EXPLICIT_LINE_REF_RE.finditer(raw_line):
                ref_path = repo_root / m.group(1)
                ref_no = int(m.group(2))
                if not ref_path.exists():
                    errors.append(
                        f"line {log_line}: referenced file does not exist: {m.group(1)}"
                    )
                    continue
                ref_lines = _get_lines(ref_path)
                if ref_no < 1 or ref_no > len(ref_lines):
                    errors.append(
                        f"line {log_line}: {m.group(1)}:L{ref_no} out of bounds "
                        f"(file has {len(ref_lines)} lines)"
                    )

    return errors


def discover_chapters(source_dir: Path, repo_root: Path) -> list[str]:
    """Return sorted relative paths of non-code .rst chapters under source/."""
    chapters: list[str] = []
    for rst in source_dir.rglob("*.rst"):
        rel = rst.relative_to(repo_root).as_posix()
        if rel.startswith("source/code/"):
            continue
        chapters.append(rel)
    return sorted(chapters)


def format_table(entries: list[ChapterEntry]) -> str:
    rows = [
        "| Chapter | Last reviewed | Decisions | Open |",
        "|---|---|---|---|",
    ]
    for entry in entries:
        d = "yes" if entry.has_decisions else "no"
        o = "yes" if entry.has_open else "no"
        rows.append(f"| `{entry.path}` | {entry.last_reviewed} | {d} | {o} |")
    return "\n".join(rows)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Report chapter review coverage and lint notes/chapter-review-log.md."
    )
    parser.add_argument(
        "--log",
        type=Path,
        default=Path("notes/chapter-review-log.md"),
        help="Path to chapter review log (default: notes/chapter-review-log.md)",
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=Path("source"),
        help="Path to Sphinx source directory (default: source)",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("."),
        help="Repository root for resolving relative paths (default: .)",
    )
    parser.add_argument(
        "--lint",
        action="store_true",
        help="Validate log structure, sort order, and disk paths; exit 1 on errors",
    )
    parser.add_argument(
        "--unreviewed",
        action="store_true",
        help="List non-code .rst files missing from the review log",
    )
    parser.add_argument(
        "--stale",
        metavar="YYYY-MM-DD",
        help="List chapters last reviewed strictly before this date",
    )
    parser.add_argument(
        "--open",
        action="store_true",
        help="List chapters that still have open items",
    )
    parser.add_argument(
        "--table",
        action="store_true",
        help="Print a full Markdown coverage table of reviewed chapters",
    )
    args = parser.parse_args(argv)

    repo_root = args.root.resolve()
    log_path = args.log if args.log.is_absolute() else repo_root / args.log
    source_dir = args.source if args.source.is_absolute() else repo_root / args.source

    entries, parse_errors = parse_log(log_path)
    errors = lint_entries(entries, parse_errors, repo_root)

    if args.lint:
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        print(f"OK: {len(entries)} chapters valid in {args.log}")
        return 0

    all_chapters = discover_chapters(source_dir, repo_root)
    reviewed_paths = {e.path for e in entries}
    unreviewed = [p for p in all_chapters if p not in reviewed_paths]

    if args.unreviewed:
        for path in unreviewed:
            print(path)
        return 0

    if args.stale:
        stale = [e for e in entries if e.last_reviewed and e.last_reviewed < args.stale]
        print(format_table(stale))
        return 0

    if args.open:
        with_open = [e for e in entries if e.has_open]
        print(format_table(with_open))
        return 0

    if args.table:
        print(format_table(entries))
        return 0

    with_decisions = sum(1 for e in entries if e.has_decisions)
    with_open = sum(1 for e in entries if e.has_open)
    print(f"Reviewed chapters:   {len(reviewed_paths)} / {len(all_chapters)}")
    print(f"Unreviewed chapters: {len(unreviewed)}")
    print(f"With decisions:      {with_decisions}")
    print(f"With open items:     {with_open}")
    print(f"Lint errors:         {len(errors)}")
    if errors:
        for err in errors:
            print(f"  ERROR: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
