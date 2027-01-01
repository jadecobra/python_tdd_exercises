import tempfile
import unittest
from pathlib import Path

from tools.mark_pagefind_ignore import main, mark_html, mark_html_dir

_CHAPTER_HTML = """\
<!DOCTYPE html>
<html>
<body>
  <div id="content" role="main" data-pagefind-body="">
    <section id="chapter-intro">
      <h1>Chapter</h1>
      <section id="open-the-project"><h2>open the project</h2></section>
      <section id="real-content"><h2>real content</h2></section>
      <section id="close-the-project" class="closing"><h2>close the project</h2></section>
      <section id="rate-pumping-python"><h2>rate pumping python</h2></section>
    </section>
  </div>
</body>
</html>
"""


class MarkPagefindIgnoreTest(unittest.TestCase):
    def test_marks_boilerplate_sections_and_leaves_content_untouched(self) -> None:
        marked = mark_html(_CHAPTER_HTML)
        self.assertIn('<section id="open-the-project" data-pagefind-ignore="all">', marked)
        self.assertIn('<section id="close-the-project" class="closing" data-pagefind-ignore="all">', marked)
        self.assertIn('<section id="rate-pumping-python" data-pagefind-ignore="all">', marked)
        self.assertIn('<section id="chapter-intro">', marked)
        self.assertIn('<section id="real-content">', marked)
        self.assertIn('<div id="content" role="main" data-pagefind-body="">', marked)

    def test_marks_utility_pages_content_div_and_not_regular_pages(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("404.html", "search.html", "genindex.html"):
                (root / name).write_text(
                    '<html><body><div id="content" role="main"><p>hi</p></div></body></html>',
                    encoding="utf-8",
                )
            confirmation = root / "hatches" / "confirmation.html"
            confirmation.parent.mkdir(parents=True)
            confirmation.write_text(
                '<html><body><div id="content" role="main"><p>confirmed</p></div></body></html>',
                encoding="utf-8",
            )
            chapter = root / "basic_objects" / "none.html"
            chapter.parent.mkdir(parents=True)
            chapter.write_text(_CHAPTER_HTML, encoding="utf-8")

            updated = mark_html_dir(root)
            self.assertEqual(updated, 5)

            for rel in ("404.html", "search.html", "genindex.html", "hatches/confirmation.html"):
                content = (root / rel).read_text(encoding="utf-8")
                self.assertIn('<div id="content" role="main" data-pagefind-ignore="all">', content)

            chapter_text = chapter.read_text(encoding="utf-8")
            self.assertNotIn('<div id="content" role="main" data-pagefind-body="" data-pagefind-ignore', chapter_text)
            self.assertIn('<section id="open-the-project" data-pagefind-ignore="all">', chapter_text)

    def test_idempotent_when_run_twice(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "404.html").write_text(
                '<div id="content" role="main"></div>',
                encoding="utf-8",
            )
            (root / "search.html").write_text(
                '<div id="content" role="main" data-pagefind-ignore="all"></div>',
                encoding="utf-8",
            )
            (root / "chapter.html").write_text(_CHAPTER_HTML, encoding="utf-8")

            first_updated = mark_html_dir(root)
            self.assertEqual(first_updated, 2)
            snapshot = {p.name: p.read_text(encoding="utf-8") for p in root.glob("*.html")}

            second_updated = mark_html_dir(root)
            self.assertEqual(second_updated, 0)
            for p in root.glob("*.html"):
                self.assertEqual(p.read_text(encoding="utf-8"), snapshot[p.name])

    def test_missing_directory_returns_nonzero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "does-not-exist"
            with self.assertRaises(FileNotFoundError):
                mark_html_dir(missing)
            self.assertEqual(main([str(missing)]), 2)


if __name__ == "__main__":
    unittest.main()
