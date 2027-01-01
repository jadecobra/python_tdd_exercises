import sphinxawesome_theme

project = 'pumping python'
copyright = '%Y, JadeCobra LLC'
author = 'Jacob Itegboje'
version = '0.1.0'
release = version

rst_prolog = """
.. role:: red
   :class: custom-red
.. role:: green
   :class: custom-green
.. role:: yellow
   :class: custom-yellow
"""
root_doc = 'index'

templates_path = ['_templates']
exclude_patterns = [
    'build',
    'notes',
    '.venv',
    'code/code_tree.rst',
    'links.rst',
    'calculator/calculator_10/calculator_links.rst',
    '404.rst',
]

extensions = [
    'sphinx_sitemap',
    'sphinx_design',
    'sphinx.ext.autosectionlabel',
    'sphinx.ext.intersphinx',
    'sphinx.ext.githubpages',
    'notfound.extension',
]

# -- Section Header Options ----------------------------------------------------
text_sectionchars = '#*=-~"+`'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinxawesome_theme"
html_permalinks_icon = sphinxawesome_theme.postprocess.Icons.permalinks_icon
html_theme_options = {
    "logo_light": "_static/dry_favicon_16x16.png",
    "logo_dark": "_static/dry_favicon_16x16.png",
    "show_prev_next": True,
}
html_sidebars = {
    "**": ["sidebar_main_nav_links.html", "sidebar_toc.html", "localtoc.html"],
}

pygments_style = "default"
pygments_style_dark = "monokai"

html_extra_path = ['robots.txt']
html_baseurl = 'https://www.pumpingpython.com/'
html_favicon = '_static/dry_favicon_16x16.png'
html_title = 'pumping python: how I solve problems with Test Driven Development'
html_short_title = 'pumping python'
html_static_path = ['_static']
html_css_files = [
    'custom.css',
    'pagefind-search.css',
    'pagefind-filters.css',
    'pagefind-extras.css',
]
html_js_files = [
    'https://widget.trustpilot.com/bootstrap/v5/tp.widget.bootstrap.min.js',
    ('pagefind-search.js', {'defer': 'defer'}),
    ('pagefind-filters.js', {'defer': 'defer'}),
    ('pagefind-extras.js', {'defer': 'defer'}),
]

sitemap_url_scheme = '{link}'
notfound_urls_prefix = '/'
notfound_context = {
    'title': 'OOPS! Page not Found',
    'body': (
        '<h1>OOPS! Page not Found</h1>\n\n'
        '<p>BRMPH?!...the page you are looking for is not here</p>\n'
        '<p>You can try:</p>\n'
        '<ul>\n'
        '  <li>Checking the URL for typos.</li>\n'
        '  <li>Going back to the <a href="/index.html">homepage</a>.</li>\n'
        '  <li>Using the <a href="/search.html">search</a> bar to find what you\'re looking for.</li>\n'
        '</ul>'
    ),
}
intersphinx_mapping = {'python': ('https://docs.python.org/3', None)}

# -- Options for ePub output -------------------------------------------------
epub_theme = 'epub'
epub_description = 'pumping python: how I solve problems with Test Driven Development'
epub_cover = ('_static/DRY.png', '')

# -- Options for LaTeX output -------------------------------------------------
latex_logo = '_static/DRY.png'
latex_show_pagerefs = True
latex_show_urls = 'inline'
latex_theme = 'manual'

latex_elements = {
    'papersize': 'a4paper',
    'pointsize': '10pt',
    'classoptions': ',openany,oneside',
    'fncychap': r'\usepackage[Bjornstrup]{fncychap}',
    'tableofcontents': r'\setcounter{tocdepth}{2}\tableofcontents',
}

latex_documents = [(
    root_doc, 'pumpingpython.tex', 'pumping python Documentation',
    'Jacob Itegboje', 'manual',
)]

suppress_warnings = [
    'ref.label',
    'autosectionlabel.*',
    'toc.not_readable',
    'toc.not_included',
]


def setup(app):
    """Exclude meta keywords from Sphinx searchindex.js without altering HTML meta tags."""
    import sphinx.search

    assert hasattr(sphinx.search, '_is_meta_keywords'), (
        'sphinx.search._is_meta_keywords missing; update search keyword exclusion hook'
    )
    # Keep <meta name="keywords"> in <head> while preventing keyword phrases from entering searchindex.js
    sphinx.search._is_meta_keywords = lambda node, lang: False

