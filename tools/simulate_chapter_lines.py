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
        content_indent = base + 2
        if raw_body:
            # Strip the RST directive body indent (base + 2), preserving real Python indent.
            # Fall back to textwrap.dedent if a block uses an unusual non-standard indent.
            min_ind = min((_indent(ln) for ln in raw_body if ln.strip() != ""), default=0)
            strip_n = content_indent if min_ind >= content_indent else min_ind
            dedented = [ln[strip_n:] if len(ln) >= strip_n else "" for ln in raw_body]
        else:
            dedented = []
        ls_raw = opts.get("lineno-start")
        ls = int(ls_raw) if ls_raw and ls_raw.isdigit() else None
        is_linenos = "linenos" in opts
        cap = opts.get("caption", "")
        if cap and cap != "terminal" and (ls is not None or is_linenos):
            blocks.append(Block(i + 1, cap, ls, is_linenos, dedented))
        i = j
    return blocks


def _has_ellipsis(body: list[str]) -> bool:
    return any(ln.strip() == "..." for ln in body)


def _find_anchor(buf: list[str], body: list[str], hint: int | None = None) -> list[int]:
    """Return all 0-based start indices in buf matching a non-trivial prefix."""
    non_empty = [ln for ln in body if ln.strip() != ""]
    if not non_empty:
        return []
    fallback_single: list[int] | None = None
    # Match stripped content so sliding-window or context-indent differences never
    # jump to an earlier identical line in a different function.
    for k in range(min(4, len(body)), 0, -1):
        prefix_s = [p.strip() for p in body[:k]]
        if all(p == "" for p in prefix_s):
            continue
        hits = [
            idx
            for idx in range(len(buf) - k + 1)
            if [ln.strip() for ln in buf[idx : idx + k]] == prefix_s
        ]
        if hint is not None and hits:
            close = [h for h in hits if abs((h + 1) - hint) <= 2]
            if len(close) == 1:
                return close
        if len(hits) == 1 and fallback_single is None:
            fallback_single = hits
    if fallback_single is not None:
        return fallback_single
    # Try exact line-count match when only the first line is unique after skipping blanks.
    if body and body[0].strip() == "":
        for offset, ln in enumerate(body):
            if ln.strip() == "":
                continue
            target_s = ln.strip()
            hits = [
                idx - offset
                for idx in range(len(buf))
                if buf[idx].strip() == target_s and idx - offset >= 0
            ]
            if len(hits) == 1:
                return hits
            if len(hits) > 1 and hint is not None:
                close = [h for h in hits if abs((h + 1) - hint) <= 2]
                if len(close) == 1:
                    return close
            break
    return []


def _find_tail_splice(buf: list[str], body: list[str], start: int) -> int | None:
    """Find the exclusive end index in buf corresponding to the end of body."""
    if not body:
        return start
    target = start + len(body)
    if target <= len(buf) and buf[target - 1].strip() == body[-1].strip():
        return target
    # Try matching the last 2 lines, then the last non-empty line, near target.
    for k in (2, 1):
        if len(body) < k:
            continue
        suffix_s = [s.strip() for s in body[-k:]]
        if all(s == "" for s in suffix_s):
            continue
        max_delta = 12 if k == 1 else 25
        lo = max(start, target - max_delta)
        hi = min(len(buf) - k + 1, target + max_delta)
        candidates = [
            idx + k
            for idx in range(lo, hi)
            if [ln.strip() for ln in buf[idx : idx + k]] == suffix_s
        ]
        if candidates:
            return min(candidates, key=lambda end_idx: abs(end_idx - target))
    # Fallback: fixed-length slice overwrite if the snippet simply grew at EOF.
    return target if target >= len(buf) else None


def _splice_top(buf: list[str], body: list[str]) -> list[str] | None:
    """Splice a line-1 (:linenos:) partial snippet onto the front of buf."""
    if not body:
        return None
    for k in range(min(3, len(body)), 0, -1):
        suffix = body[-k:]
        if all(s.strip() == "" for s in suffix):
            continue
        hits = [
            idx
            for idx in range(len(buf) - k + 1)
            if buf[idx : idx + k] == suffix
        ]
        if len(hits) == 1:
            return body + buf[hits[0] + k :]
    return None


def _update_buffer(buf: list[str], start: int, body: list[str]) -> list[str]:
    """Splice snippet lines into buf at start, handling insertions and deletions."""
    end = _find_tail_splice(buf, body, start)
    if end is not None:
        return buf[:start] + body + buf[end:]
    fallback_end = start + len(body)
    if fallback_end <= len(buf):
        return buf[:start] + body + buf[fallback_end:]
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

        # Line-1 (:linenos:) update or reset
        if declared == 1 and blk.is_linenos:
            if _has_ellipsis(blk.lines):
                print(f"  L{blk.rst_line:4d}: OK    ls=1 (top-of-file ellipsis; buffer kept)")
                ok += 1
                continue
            spliced = _splice_top(buf, blk.lines)
            if spliced is not None:
                buf = spliced
                synced = True
                print(f"  L{blk.rst_line:4d}: OK    ls=1 (spliced top of file, len={len(buf)})")
                ok += 1
            elif synced and blk.lines and buf and buf[0] == blk.lines[0]:
                buf = _update_buffer(buf, 0, blk.lines)
                print(f"  L{blk.rst_line:4d}: OK    ls=1 (matches top of file, len={len(buf)})")
                ok += 1
            elif len(buf) <= len(blk.lines) + 4:
                buf = list(blk.lines)
                synced = True
                print(f"  L{blk.rst_line:4d}: RESET ls=1 len={len(blk.lines)}")
                ok += 1
            else:
                synced = False
                print(f"  L{blk.rst_line:4d}: CHECK ls=1 (new top-of-file snippet; skipped)")
                skipped += 1
            continue

        if not synced:
            skipped += 1
            continue

        if _has_ellipsis(blk.lines):
            # Validate start line against the pre-ellipsis top anchor without mutating buf.
            pre = []
            for ln in blk.lines:
                if ln.strip() == "...":
                    break
                pre.append(ln)
            hits = _find_anchor(buf, pre, hint=declared) if pre else []
            if len(hits) == 1:
                actual = hits[0] + 1
                if actual == declared:
                    print(f"  L{blk.rst_line:4d}: OK    ls={declared} (ellipsis check, actual={actual})")
                    ok += 1
                else:
                    print(f"  L{blk.rst_line:4d}: DRIFT ls={declared} actual={actual} ({pre[0].strip()[:50]})")
                    drift += 1
            else:
                print(f"  L{blk.rst_line:4d}: ELLIP ls={declared} (body has '...'; buffer kept)")
                skipped += 1
            continue

        hits = _find_anchor(buf, blk.lines, hint=declared)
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
