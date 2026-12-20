"""Tests for tools/generate_llms_txt.py."""

from pathlib import Path
import tempfile
import unittest

from tools.generate_llms_txt import build_llms_txt, generate_llms_txt


class GenerateLlmsTxtTests(unittest.TestCase):
    def test_builds_sections_titles_and_descriptions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sitemap.xml").write_text(
                """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.pumpingpython.com/index.html</loc></url>
  <url><loc>https://www.pumpingpython.com/basic_objects/none/none.html</loc></url>
  <url><loc>https://www.pumpingpython.com/404.html</loc></url>
  <url><loc>https://www.pumpingpython.com/missing.html</loc></url>
</urlset>
""",
                encoding="utf-8",
            )
            (root / "index.html").write_text(
                """<html><head>
<title>Home | Pumping Python</title>
<meta name="description" content="Hands-on Python TDD exercises.">
</head><body></body></html>""",
                encoding="utf-8",
            )
            none_page = root / "basic_objects" / "none" / "none.html"
            none_page.parent.mkdir(parents=True)
            none_page.write_text(
                """<html><head>
<title>what is None? | Pumping Python</title>
<meta content="Learn None with unittest &amp; pytest." name="description">
</head><body></body></html>""",
                encoding="utf-8",
            )
            (root / "404.html").write_text(
                "<html><head><title>Not Found</title></head><body></body></html>",
                encoding="utf-8",
            )

            content = build_llms_txt(root)

            expected = """# Documentation

> Generated documentation

## Index.html

- [Home | Pumping Python](https://www.pumpingpython.com/index.html): Hands-on Python TDD exercises.

## Basic_objects

- [what is None? | Pumping Python](https://www.pumpingpython.com/basic_objects/none/none.html): Learn None with unittest & pytest.

## 404.html

- [Not Found](https://www.pumpingpython.com/404.html)
"""
            self.assertEqual(content, expected)

    def test_generate_writes_llms_txt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sitemap.xml").write_text(
                """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.pumpingpython.com/index.html</loc></url>
</urlset>""",
                encoding="utf-8",
            )
            (root / "index.html").write_text(
                "<html><head><title>Home</title></head><body></body></html>",
                encoding="utf-8",
            )

            out = generate_llms_txt(root)

            self.assertEqual(out, root / "llms.txt")
            self.assertIn("- [Home](https://www.pumpingpython.com/index.html)", out.read_text())

    def test_missing_sitemap_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                build_llms_txt(Path(tmp))


if __name__ == "__main__":
    unittest.main()
