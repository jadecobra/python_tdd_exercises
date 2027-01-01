"""Mark boilerplate sections and utility pages to be ignored by Pagefind.

Scans built HTML files under ``build/html`` and adds
``data-pagefind-ignore="all"`` to:
- ``<section id="open-the-project">``, ``<section id="close-the-project">``,
  and ``<section id="rate-pumping-python">`` across all HTML pages.
- ``<div id="content" role="main">`` inside ``404.html``, ``search.html``, and
  ``genindex.html``.

Idempotent when run multiple times.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

_BOILERPLATE_SECTION_IDS = frozenset({
    "open-the-project",
    "close-the-project",
    "rate-pumping-python",
})
_UTILITY_PAGES = frozenset({
    "404.html",
    "search.html",
    "genindex.html",
    "hatches/confirmation.html",
})

_SECTION_TAG_RE = re.compile(
    r"<section\b((?:[^\"'>]|\"[^\"]*\"|'[^']*')*)>",
    re.IGNORECASE,
)
_DIV_TAG_RE = re.compile(
    r"<div\b((?:[^\"'>]|\"[^\"]*\"|'[^']*')*)>",
    re.IGNORECASE,
)
_IGNORE_ATTR_RE = re.compile(
    r"(?:^|\s)data-pagefind-ignore(?:\s*=|\s|$)",
    re.IGNORECASE,
)


def _get_attr(attrs: str, name: str) -> str | None:
    pattern = re.compile(
        rf'(?:^|\s){re.escape(name)}\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))',
        re.IGNORECASE,
    )
    match = pattern.search(attrs)
    if match is None:
        return None
    for group in match.groups():
        if group is not None:
            return group
    return None


def _with_pagefind_ignore(tag_name: str, attrs: str) -> str:
    if _IGNORE_ATTR_RE.search(attrs):
        return f"<{tag_name}{attrs}>"
    return f'<{tag_name}{attrs} data-pagefind-ignore="all">'


def mark_html(html: str, *, is_utility_page: bool = False) -> str:
    """Return HTML with data-pagefind-ignore="all" on target boilerplate/utility tags."""
    def _replace_section(match: re.Match[str]) -> str:
        attrs = match.group(1)
        if _get_attr(attrs, "id") in _BOILERPLATE_SECTION_IDS:
            return _with_pagefind_ignore("section", attrs)
        return match.group(0)

    rewritten = _SECTION_TAG_RE.sub(_replace_section, html)

    if is_utility_page:
        def _replace_div(match: re.Match[str]) -> str:
            attrs = match.group(1)
            if _get_attr(attrs, "id") == "content" and _get_attr(attrs, "role") == "main":
                return _with_pagefind_ignore("div", attrs)
            return match.group(0)

        rewritten = _DIV_TAG_RE.sub(_replace_div, rewritten)

    return rewritten


def mark_html_dir(html_dir: Path) -> int:
    """Mark all matching HTML files under ``html_dir`` in place.

    Returns the number of files updated.
    """
    if not html_dir.is_dir():
        raise FileNotFoundError(html_dir)

    updated = 0
    for html_file in sorted(html_dir.rglob("*.html")):
        rel_path = html_file.relative_to(html_dir).as_posix()
        is_utility = rel_path in _UTILITY_PAGES
        original = html_file.read_text(encoding="utf-8")
        rewritten = mark_html(original, is_utility_page=is_utility)
        if rewritten != original:
            html_file.write_text(rewritten, encoding="utf-8")
            updated += 1
    return updated


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: mark_pagefind_ignore.py BUILD_HTML", file=sys.stderr)
        return 2
    try:
        mark_html_dir(Path(argv[0]))
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
