"""Small helpers shared by the FAIRify recipe directives."""
import posixpath
from pathlib import Path

import yaml

STATIC_DIR = Path(__file__).resolve().parent.parent / "_static"


def static_uri(env, path):
    """Relative URI from the current document to a file in _static/.

    Using relative links (instead of '/_static/...') keeps the site working
    when it is served from a sub-path, as on GitHub Pages.
    """
    here = posixpath.dirname(env.docname)
    return posixpath.relpath(posixpath.join("_static", path), here or ".")


def load_yaml(name):
    with open(STATIC_DIR / name, encoding="utf-8") as f:
        return yaml.safe_load(f) or []


def current_recipe_id(env):
    """Recipe identifier (e.g. FCB006) set by the panels_fairplus directive."""
    return env.temp_data.get("fairify_recipe_id")


def side_card(header_html, body_html):
    return (
        '<div class="fy-side-card">'
        f'<div class="fy-side-card-header">{header_html}</div>'
        f'<div class="fy-side-card-body">{body_html}</div>'
        "</div>"
    )
