"""Sphinx configuration for the FAIRify Recipes.

A FAIRify (TDCC-LSH) branded subset of the FAIR Cookbook
(https://faircookbook.elixir-europe.org/), built with plain Sphinx + MyST.
"""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.abspath("_ext"))

# -- Project -----------------------------------------------------------------

project = "FAIRify Recipes"
author = "the FAIRify project and FAIR Cookbook contributors"
copyright = f"{date.today().year}, {author}"

# In GitHub Actions, GITHUB_REPOSITORY ("owner/repo") is set; use it to derive
# the repository links and the GitHub Pages URL. FAIRIFY_REPOSITORY and
# FAIRIFY_BASEURL override these, e.g. for a custom domain.
repository = os.environ.get("FAIRIFY_REPOSITORY") or os.environ.get("GITHUB_REPOSITORY", "")
if os.environ.get("FAIRIFY_BASEURL"):
    html_baseurl = os.environ["FAIRIFY_BASEURL"].rstrip("/") + "/"
elif "/" in repository:
    owner, repo = repository.split("/", 1)
    html_baseurl = f"https://{owner.lower()}.github.io/{repo}/"
else:
    html_baseurl = ""

# -- General -----------------------------------------------------------------

extensions = [
    "myst_parser",
    "sphinx_design",
    "sphinx_copybutton",
    "sphinx_togglebutton",
    "sphinxcontrib.bibtex",
    # local extensions (in _ext/), ported from the FAIR Cookbook
    "authors_fairplus",
    "license_fairplus",
    "panels_fairplus",
    "rdmkit_panel",
    "fairsharing_panel",
]

root_doc = "index"
source_suffix = {".md": "markdown"}
exclude_patterns = [
    "_build", "background", "scripts", "README.md", "CONTRIBUTING.md", "Thumbs.db", ".DS_Store", ".venv", "venv",
    "node_modules", ".github",
]
templates_path = ["_templates"]

myst_enable_extensions = [
    "colon_fence", "deflist", "dollarmath", "html_image", "substitution", "tasklist",
]
myst_url_schemes = ["mailto", "http", "https", "ftp"]
myst_heading_anchors = 3
# keep footnotes (incl. {footcite} references) where {footbibliography} puts
# them, i.e. inside the "References" dropdown, instead of at the page end
myst_footnote_sort = False
myst_footnote_transition = False

bibtex_bibfiles = ["_bibliography/bibliography-faircookbook.bib"]
bibtex_reference_style = "author_year"
bibtex_default_style = "plain"

# -- HTML --------------------------------------------------------------------

html_theme = "sphinx_book_theme"
html_title = "FAIRify Recipes"
html_logo = "_static/images/logo/tdcc-lsh-logo.png"
html_favicon = "_static/images/logo/favicon.ico"
html_static_path = ["_static"]
html_css_files = ["css/fairify.css"]
html_js_files = [
    "js/mermaid.min.js",
    ("js/fairify.js", {"defer": "defer"}),
]
html_last_updated_fmt = "%Y-%m-%d"
html_show_sourcelink = False
html_copy_source = False

html_theme_options = {
    "home_page_in_toc": True,
    "show_navbar_depth": 2,
    "use_download_button": False,
    "logo": {"alt_text": "FAIRify Recipes - TDCC-LSH"},
    "pygments_light_style": "tango",
    "pygments_dark_style": "monokai",
    "extra_footer": (
        '<p>FAIRify is a <a href="https://tdcc.nl/lsh/projects/fairify/">TDCC-LSH</a> '
        "project. The recipes come from "
        '<a href="https://faircookbook.elixir-europe.org/">The FAIR Cookbook</a> '
        "(FAIRplus / ELIXIR) and are licensed under "
        '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>'
    ),
}
if repository:
    html_theme_options.update({
        "repository_url": f"https://github.com/{repository}",
        "repository_branch": os.environ.get("FAIRIFY_BRANCH", "main"),
        "use_repository_button": True,
        "use_issues_button": True,
        "use_edit_page_button": True,
    })

# sphinx-sitemap needs the public URL, so only enable it when that is known
# (always the case in the GitHub Action).
if html_baseurl:
    extensions.append("sphinx_sitemap")
    sitemap_url_scheme = "{link}"
