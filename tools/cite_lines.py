"""Print exact 1-based line numbers and verify line citations from disk.

Use this tool to read exact line numbers directly from primary source files
instead of estimating them from unnumbered text windows.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Sequence


def read_lines(path: Path) -> list[str]:
    """Read UTF-8 text lines preserving 1-based indexing via enumerate(..., 1)."""
    return path.read_text(encoding="utf-8").splitlines()


def format_line(path: Path, line_no: int, text: str, *, link: bool = False) -> str:
    """Format a single source line with its 1-based line number."""
    if link:
        return f"file://{path.resolve()}#L{line_no}  {text}"
    return f"L{line_no}  {text}"


def select_range(lines: list[str], start: int, end: int) -> list[tuple[int, str]]:
    """Return (line_no, text) pairs for inclusive 1-based [start, end]."""
    if start < 1 or end < start or end > len(lines):
        raise ValueError(
            f"line range {start}-{end} out of bounds for file with {len(lines)} lines"
        )
    return [(n, lines[n - 1]) for n in range(start, end + 1)]


def grep_lines(
    lines: list[str],
    pattern: str,
    *,
    fixed: bool = False,
    ignore_case: bool = False,
    context: int = 0,
) -> list[tuple[int, str]]:
    """Return matching (line_no, text) pairs with optional context lines."""
    if fixed:
        needle = pattern.lower() if ignore_case else pattern
        matched = [
            idx
            for idx, line in enumerate(lines)
            if needle in (line.lower() if ignore_case else line)
        ]
    else:
        flags = re.IGNORECASE if ignore_case else 0
        regex = re.compile(pattern, flags)
        matched = [idx for idx, line in enumerate(lines) if regex.search(line)]

    if not matched:
        return []

    keep: set[int] = set()
    for idx in matched:
        lo = max(0, idx - context)
        hi = min(len(lines) - 1, idx + context)
        keep.update(range(lo, hi + 1))

    return [(idx + 1, lines[idx]) for idx in sorted(keep)]


def verify_citation(path: Path, line_no: int, expected: str) -> str | None:
    """Return an error string if line_no does not exist or lacks expected text."""
    if not path.exists():
        return f"file does not exist: {path}"
    lines = read_lines(path)
    if line_no < 1 or line_no > len(lines):
        return f"{path}:L{line_no} out of bounds (file has {len(lines)} lines)"
    actual = lines[line_no - 1]
    if expected not in actual:
        return f"{path}:L{line_no} mismatch: {expected!r} not in {actual!r}"
    return None


def _parse_range(spec: str) -> tuple[int, int]:
    m = re.fullmatch(r"(\d+)(?:-(\d+))?", spec.strip())
    if not m:
        raise argparse.ArgumentTypeError(
            f"invalid line range {spec!r} (expected N or START-END)"
        )
    start = int(m.group(1))
    end = int(m.group(2)) if m.group(2) else start
    return start, end


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print exact 1-based line numbers or verify line citations."
    )
    parser.add_argument("file", type=Path, help="Target file path")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--grep",
        metavar="PATTERN",
        help="Search lines matching regex (or literal with -F)",
    )
    mode.add_argument(
        "--lines",
        type=_parse_range,
        metavar="START[-END]",
        help="Print inclusive 1-based line range",
    )
    mode.add_argument(
        "--verify",
        nargs=2,
        metavar=("LINE", "SUBSTRING"),
        help="Exit 1 unless LINE contains SUBSTRING",
    )
    parser.add_argument("-F", "--fixed", action="store_true", help="Treat --grep as literal")
    parser.add_argument("-i", "--ignore-case", action="store_true", help="Case-insensitive --grep")
    parser.add_argument("-C", "--context", type=int, default=0, help="Context lines around --grep hits")
    parser.add_argument(
        "--link",
        action="store_true",
        help="Output clickable file:///abs/path#L<N> links instead of L<N>",
    )
    args = parser.parse_args(argv)

    path: Path = args.file
    if args.verify is not None:
        line_str, substring = args.verify
        if not line_str.isdigit():
            print(f"ERROR: LINE must be a positive integer, got {line_str!r}", file=sys.stderr)
            return 1
        err = verify_citation(path, int(line_str), substring)
        if err:
            print(f"ERROR: {err}", file=sys.stderr)
            return 1
        print(f"OK: {path}:L{int(line_str)} contains {substring!r}")
        return 0

    if not path.exists():
        print(f"ERROR: file does not exist: {path}", file=sys.stderr)
        return 1

    lines = read_lines(path)
    if args.lines is not None:
        start, end = args.lines
        try:
            selected = select_range(lines, start, end)
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
    else:
        selected = grep_lines(
            lines,
            args.grep,
            fixed=args.fixed,
            ignore_case=args.ignore_case,
            context=max(0, args.context),
        )
        if not selected:
            print(f"ERROR: no matches for {args.grep!r} in {path}", file=sys.stderr)
            return 1

    for line_no, text in selected:
        print(format_line(path, line_no, text, link=args.link))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
