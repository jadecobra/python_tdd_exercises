"""Generate llms.txt from a built Sphinx HTML directory and its sitemap.xml."""

from __future__ import annotations

import html
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


class _PageMetaParser(HTMLParser):
    """Extract <title> and <meta name='description'> from an HTML page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._in_title = False
        self._title_parts: list[str] = []
        self.description: str = ""

    @property
    def title(self) -> str:
        return " ".join("".join(self._title_parts).split())

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_lower = tag.lower()
        if tag_lower == "title":
            self._in_title = True
        elif tag_lower == "meta":
            attr_map = {k.lower(): (v or "") for k, v in attrs}
            if attr_map.get("name", "").lower() == "description":
                content = attr_map.get("content", "")
                if content and not self.description:
                    self.description = " ".join(html.unescape(content).split())

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_parts.append(data)


def _read_sitemap_urls(sitemap_path: Path) -> list[str]:
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    urls: list[str] = []
    for elem in root.iter():
        if elem.tag.endswith("loc") and elem.text:
            url = elem.text.strip()
            if url:
                urls.append(url)
    return urls


def _extract_page_meta(html_path: Path) -> tuple[str, str]:
    parser = _PageMetaParser()
    parser.feed(html_path.read_text(encoding="utf-8", errors="replace"))
    parser.close()
    return parser.title, parser.description


def _section_name(rel_path: str) -> str:
    first = rel_path.split("/", 1)[0]
    return first.capitalize() if first else "Index.html"


def build_llms_txt(html_dir: Path) -> str:
    """Build llms.txt contents from html_dir/sitemap.xml and built HTML files."""
    sitemap_path = html_dir / "sitemap.xml"
    if not sitemap_path.is_file():
        raise FileNotFoundError(sitemap_path)

    sections: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for url in _read_sitemap_urls(sitemap_path):
        rel_path = urlparse(url).path.lstrip("/")
        if not rel_path:
            rel_path = "index.html"
        html_path = html_dir / rel_path
        if not html_path.is_file():
            continue
        title, description = _extract_page_meta(html_path)
        if not title:
            title = rel_path
        section = _section_name(rel_path)
        sections[section].append((title, url, description))

    lines = ["# Documentation", "", "> Generated documentation", ""]
    for section, entries in sections.items():
        lines.append(f"## {section}")
        lines.append("")
        for title, url, description in sorted(entries, key=lambda item: item[1]):
            if description:
                lines.append(f"- [{title}]({url}): {description}")
            else:
                lines.append(f"- [{title}]({url})")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def generate_llms_txt(html_dir: Path) -> Path:
    """Write html_dir/llms.txt from the built site in html_dir."""
    output_path = html_dir / "llms.txt"
    output_path.write_text(build_llms_txt(html_dir), encoding="utf-8")
    return output_path


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    html_dir = Path(args[0]) if args else Path("build/html")
    output = generate_llms_txt(html_dir)
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
