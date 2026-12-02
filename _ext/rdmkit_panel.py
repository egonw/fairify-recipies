"""Card linking a recipe to related RDMkit pages.

Ported from the FAIR Cookbook; the mapping comes from
_static/faircookbook_rdmkit_mapping.yml (refresh with `make mappings`).
"""
import html

from docutils import nodes
from docutils.parsers.rst import Directive, directives

from fairify_utils import current_recipe_id, load_yaml, side_card, static_uri


class RDMkitPanel(Directive):
    has_content = False
    option_spec = {"inline": directives.unchanged}

    def run(self):
        env = self.state.document.settings.env
        recipe_id = current_recipe_id(env)
        links = {}
        for page in load_yaml("faircookbook_rdmkit_mapping.yml"):
            if any(l.get("fcb_id") == recipe_id for l in page.get("links", [])):
                links[page["rdmkit_title"]] = page["rdmkit_filename"]
        if not links:
            return []
        items = "".join(
            f'<li><a href="https://rdmkit.elixir-europe.org/{html.escape(fn)}" target="_blank" '
            f'rel="noopener">{html.escape(title)}</a></li>'
            for title, fn in links.items())
        logo = static_uri(env, "images/logo/RDMkit_logo.svg")
        markup = side_card(f'<img alt="RDMkit logo" height="40" src="{logo}">',
                           f"<p>Learn more about:</p><ul>{items}</ul>")
        return [nodes.raw("", markup, format="html")]


def setup(app):
    app.add_directive("rdmkit_panel", RDMkitPanel)
    return {"version": "0.2", "parallel_read_safe": True, "parallel_write_safe": True}
