"""Card listing the FAIRsharing records that appear in a recipe.

Ported from the FAIR Cookbook; the mapping comes from
_static/faircookbook_FAIRsharing_mapping.yml.
"""
import html

from docutils import nodes
from docutils.parsers.rst import Directive, directives

from fairify_utils import current_recipe_id, load_yaml, side_card, static_uri


class FAIRsharingPanel(Directive):
    has_content = False
    option_spec = {"inline": directives.unchanged}

    def run(self):
        env = self.state.document.settings.env
        recipe_id = current_recipe_id(env)
        links = {}
        for record in load_yaml("faircookbook_FAIRsharing_mapping.yml"):
            if any(l.get("fcb_id") == recipe_id for l in record.get("links", [])):
                links[record["FAIRsharing_title"]] = record["FAIRsharing_id"]
        if not links:
            return []
        items = "".join(
            f'<li><a href="{html.escape(links[t])}" target="_blank" rel="noopener">{html.escape(t)}</a></li>'
            for t in sorted(links))
        logo = static_uri(env, "images/logo/fairsharing-logo.png")
        markup = side_card(f'<img alt="FAIRsharing logo" height="40" src="{logo}">',
                           f"<p>FAIRsharing records appearing in this recipe:</p><ul>{items}</ul>")
        return [nodes.raw("", markup, format="html")]


def setup(app):
    app.add_directive("fairsharing_panel", FAIRsharingPanel)
    return {"version": "0.2", "parallel_read_safe": True, "parallel_write_safe": True}
