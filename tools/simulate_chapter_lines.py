"""Best-effort cumulative file simulator for chapter RST :lineno-start: checks.

Walks `.. code-block:: python` snippets for a single :caption: file, anchors
each window into an in-memory buffer of the evolving file, and flags exact
:lineno-start: mismatches without guessing on ambiguous prose edits.
"""

from __future__ import annotations

import argparse
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Block:
    rst_line: int
    caption: str
    lineno_start: int | None
    is_linenos: bool
    lines: list[str]


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def _parse_blocks(path: Path) -> list[Block]:
    text = path.read_text().splitlines()
    blocks: list[Block] = []
    i = 0
    while i < len(text):
        stripped = text[i].lstrip(" ")
        if not stripped.startswith(".. code-block:: python"):
            i += 1
            continue
        base = _indent(text[i])
        opts: dict[str, str] = {}
        j = i + 1
        while j < len(text) and text[j].strip() != "" and _indent(text[j]) > base:
            opt = text[j].strip()
            if opt.startswith(":"):
                key, _, value = opt[1:].partition(":")
                opts[key.strip()] = value.strip()
            j += 1
        while j < len(text) and text[j].strip() == "":
            j += 1
        raw_body: list[str] = []
        while j < len(text):
            if text[j].strip() == "":
                raw_body.append("")
                j += 1
            elif _indent(text[j]) > base:
                raw_body.append(text[j])
                j += 1
            else:
                break
        while raw_body and raw_body[-1] == "":
            raw_body.pop()
        dedented = textwrap.dedent("\n".join(raw_body)).splitlines() if raw_body else []
        ls_raw = opts.get("lineno-start")
        ls = int(ls_raw) if ls_raw and ls_raw.isdigit() else None
        is_linenos = "linenos" in opts
        cap = opts.get("caption", "")
        if cap and cap != "terminal" and (ls is not None or is_linenos):
            blocks.append(Block(i + 1, cap, ls, is_linenos, dedented))
        i = j
    return blocks


def _find_anchor(buf: list[str], body: list[str]) -> list[int]:
    """Return all 0-based start indices in buf matching a non-trivial prefix."""
    non_empty = [ln for ln in body if ln.strip() != ""]
    if not non_empty:
        return []
    first = body[0]
    # Try longest exact prefix match first (up to 4 lines), falling back to 1st line.
    for k in range(min(4, len(body)), 0, -1):
        prefix = body[:k]
        if all(p.strip() == "" for p in prefix):
            continue
        hits = [
            idx
            for idx in range(len(buf) - k + 1)
            if buf[idx : idx + k] == prefix
        ]
        if len(hits) == 1:
            return hits
    # Fallback: match the first non-blank line in body and adjust offset.
    for offset, ln in enumerate(body):
        if ln.strip() == "":
            continue
        hits = [idx - offset for idx in range(len(buf)) if buf[idx] == ln and idx - offset >= 0]
        if len(hits) == 1:
            return hits
        return hits
    return [idx for idx in range(len(buf)) if buf[idx] == first]


def _update_buffer(buf: list[str], start: int, body: list[str]) -> list[str]:
    """Apply snippet lines at start, preserving untouched lines before/after."""
    end = start + len(body)
    if end <= len(buf):
        return buf[:start] + body + buf[end:]
    return buf[:start] + body


def simulate(blocks: list[Block], caption: str) -> tuple[int, int, int]:
    """Simulate blocks for one caption. Returns (ok, drift, skipped)."""
    buf: list[str] = []
    synced = False
    ok = 0
    drift = 0
    skipped = 0
    print(f"== {caption} ({len(blocks)} blocks) ==")
    for blk in blocks:
        declared = 1 if (blk.is_linenos and blk.lineno_start is None) else blk.lineno_start
        if not buf:
            if declared == 1:
                buf = list(blk.lines)
                synced = True
                print(f"  L{blk.rst_line:4d}: INIT  ls=1 len={len(blk.lines)}")
                ok += 1
            else:
                skipped += 1
                print(f"  L{blk.rst_line:4d}: SKIP  ls={declared} (no initial line-1 buffer)")
            continue

        if declared is None:
            skipped += 1
            continue

        # Direct line-1 reset (e.g., showing top of file again)
        if declared == 1 and blk.is_linenos:
            first_match = [idx for idx, ln in enumerate(buf) if blk.lines and ln == blk.lines[0]]
            if not first_match and len(buf) <= len(blk.lines) + 4:
                buf = list(blk.lines)
                synced = True
                print(f"  L{blk.rst_line:4d}: RESET ls=1 len={len(blk.lines)}")
                ok += 1
            elif first_match and synced:
                buf = _update_buffer(buf, 0, blk.lines)
                print(f"  L{blk.rst_line:4d}: OK    ls=1 (matches top of file)")
                ok += 1
            else:
                synced = False
                print(f"  L{blk.rst_line:4d}: CHECK ls=1 (new top-of-file snippet; skipped)")
                skipped += 1
            continue

        if not synced:
            skipped += 1
            continue

        hits = _find_anchor(buf, blk.lines)
        if len(hits) == 1:
            actual = hits[0] + 1
            if actual == declared:
                buf = _update_buffer(buf, hits[0], blk.lines)
                print(f"  L{blk.rst_line:4d}: OK    ls={declared} (actual={actual})")
                ok += 1
            else:
                print(f"  L{blk.rst_line:4d}: DRIFT ls={declared} actual={actual} ({blk.lines[0].strip()[:50]})")
                drift += 1
        else:
            # Cannot uniquely anchor after unshown prose edits/moves; stop
            # reporting DRIFT until the next clean line-1 reset.
            label = "AMBIG" if len(hits) > 1 else "NOHIT"
            synced = False
            print(
                f"  L{blk.rst_line:4d}: {label} ls={declared} "
                f"matches={len(hits)} (unsynced from here; {blk.lines[0].strip()[:50]})"
            )
            skipped += 1
    print(f"Summary [{caption}]: ok={ok}, drift={drift}, unverified={skipped}\n")
    return ok, drift, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rst", type=Path, help="Path to chapter .rst file")
    parser.add_argument("--caption", help="Only simulate blocks with this :caption:")
    args = parser.parse_args(argv)

    if not args.rst.is_file():
        print(f"error: file not found: {args.rst}", file=sys.stderr)
        return 2

    blocks = _parse_blocks(args.rst)
    if args.caption:
        blocks = [b for b in blocks if b.caption == args.caption]

    groups: dict[str, list[Block]] = {}
    for blk in blocks:
        groups.setdefault(blk.caption, []).append(blk)

    total_drift = 0
    for cap, cap_blocks in groups.items():
        _, drift, _ = simulate(cap_blocks, cap)
        total_drift += drift

    return 1 if total_drift else 0


if __name__ == "__main__":
    raise SystemExit(main())
