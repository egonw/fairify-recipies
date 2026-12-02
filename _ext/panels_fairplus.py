"""The 'Recipe Overview' card shown at the top of each recipe.

Ported from the FAIR Cookbook (FAIRplus) extension of the same name; it no
longer depends on sphinx-panels and renders FAIRify-branded HTML. The card
also embeds Bioschemas JSON-LD markup for the recipe.
"""
import html
import json

from docutils import nodes
from docutils.parsers.rst import Directive, directives
from sphinx.util import logging

from fairify_utils import static_uri
from global_variables_fairplus import (
    CONTROLLED_VOCABULARY_DIFFICULTY_LEVEL,
    CONTROLLED_VOCABULARY_EXECUTABLE_CODE,
    CONTROLLED_VOCABULARY_INTENDED_AUDIENCE,
    CONTROLLED_VOCABULARY_MATURITY_INDICATOR,
    CONTROLLED_VOCABULARY_MATURITY_LEVEL,
    CONTROLLED_VOCABULARY_RECIPE_TYPE,
)

logger = logging.getLogger(__name__)

ORIGINAL_SITE = "https://faircookbook.elixir-europe.org/"
FCB_ID_PREFIX = "https://w3id.org/faircookbook/"


def _split_list(value):
    return [v.strip() for v in value.split(",") if v.strip()]


class PanelFairplus(Directive):
    has_content = False
    final_argument_whitespace = True
    option_spec = {
        "identifier_text": directives.unchanged_required,
        "identifier_link": directives.unchanged_required,
        "difficulty_level": directives.unchanged_required,
        "reading_time_minutes": directives.unchanged_required,
        "recipe_type": directives.unchanged_required,
        "has_executable_code": directives.unchanged_required,
        "intended_audience": directives.unchanged_required,
        "maturity_level": directives.unchanged_required,
        "maturity_indicator": directives.unchanged_required,
        "recipe_name": directives.unchanged_required,
    }

    def _check(self, condition, message):
        if not condition:
            raise self.error(f"panels_fairplus: {message}")

    def _clean_options(self):
        o = {k: str(v).strip().strip("'\"") for k, v in self.options.items()}
        for name in self.option_spec:
            self._check(o.get(name), f"option '{name}' is required and must be non-empty")

        self._check(o["identifier_link"].startswith(("http://", "https://")),
                    "identifier_link must start with http:// or https://")
        self._check(o["difficulty_level"] in CONTROLLED_VOCABULARY_DIFFICULTY_LEVEL,
                    f"difficulty_level must be one of {', '.join(CONTROLLED_VOCABULARY_DIFFICULTY_LEVEL)}")
        self._check(o["recipe_type"] in CONTROLLED_VOCABULARY_RECIPE_TYPE,
                    f"recipe_type must be one of {', '.join(CONTROLLED_VOCABULARY_RECIPE_TYPE)}")
        self._check(o["reading_time_minutes"].isdigit() and int(o["reading_time_minutes"]) > 0,
                    "reading_time_minutes must be a positive integer")
        self._check(o["maturity_level"] in CONTROLLED_VOCABULARY_MATURITY_LEVEL,
                    f"maturity_level must be one of {', '.join(CONTROLLED_VOCABULARY_MATURITY_LEVEL)}")
        self._check(o["has_executable_code"] in CONTROLLED_VOCABULARY_EXECUTABLE_CODE,
                    "has_executable_code must be 'yeah' or 'nope'")

        audience = _split_list(o["intended_audience"])
        self._check(audience, "intended_audience needs at least one value")
        for a in audience:
            self._check(a in CONTROLLED_VOCABULARY_INTENDED_AUDIENCE, f"unknown intended_audience '{a}'")

        indicators = _split_list(o["maturity_indicator"])
        for i in indicators:
            self._check(i in CONTROLLED_VOCABULARY_MATURITY_INDICATOR, f"unknown maturity_indicator '{i}'")

        self._check(":" not in o["recipe_name"], "':' is not allowed in recipe_name")

        o["difficulty_level"] = int(o["difficulty_level"])
        o["reading_time_minutes"] = int(o["reading_time_minutes"])
        o["intended_audience"] = audience
        o["maturity_indicator"] = indicators
        return o

    # -- HTML ---------------------------------------------------------------

    @staticmethod
    def _audience_html(audience):
        tags = []
        for target in audience:
            term, curie = CONTROLLED_VOCABULARY_INTENDED_AUDIENCE[target].split("|")
            if curie == "NA":
                tags.append(html.escape(term))
            else:
                tags.append(f'<a href="http://purl.obolibrary.org/obo/{curie}">{html.escape(term)}</a>')
        return ", ".join(tags)

    @staticmethod
    def _indicators_html(indicators):
        chips = []
        for i in indicators:
            label = CONTROLLED_VOCABULARY_MATURITY_INDICATOR[i].strip("[]")
            if label == "not applicable":
                chips.append('<span class="fy-chip fy-chip-muted">not applicable</span>')
            else:
                chips.append(f'<a class="fy-chip" href="https://w3id.org/Data-Maturity/{label}" '
                             f'target="_blank" rel="noopener">{label}</a>')
        return "".join(chips) or '<span class="fy-chip fy-chip-muted">none</span>'

    @staticmethod
    def _from_fair_cookbook(o):
        return o["identifier_link"].startswith(FCB_ID_PREFIX)

    def _origin_html(self, o):
        if self._from_fair_cookbook(o):
            return f'Originally published in the <a href="{ORIGINAL_SITE}">FAIR Cookbook</a>. '
        return ""

    def _card_html(self, o, logo_uri):
        flames = "".join(
            f'<i class="fa-solid fa-fire{"" if n < o["difficulty_level"] else " fy-off"}"></i>'
            for n in range(5))
        difficulty = CONTROLLED_VOCABULARY_DIFFICULTY_LEVEL[str(o["difficulty_level"])]
        maturity = CONTROLLED_VOCABULARY_MATURITY_LEVEL[o["maturity_level"]]
        ident = html.escape(o["identifier_text"])
        link = html.escape(o["identifier_link"])
        return f"""
<div class="fy-recipe-card">
  <div class="fy-recipe-card-stats">
    <div class="fy-recipe-card-label">Recipe overview</div>
    <div class="fy-stat"><i class="fa-regular fa-clock"></i>
      <div><span>Reading time</span>{o["reading_time_minutes"]} minutes</div></div>
    <div class="fy-stat"><i class="fa-regular fa-circle-play"></i>
      <div><span>Executable code</span>{CONTROLLED_VOCABULARY_EXECUTABLE_CODE[o["has_executable_code"]]}</div></div>
    <div class="fy-stat"><i class="fa-solid fa-gauge"></i>
      <div><span>Difficulty</span><span class="fy-flames" title="{difficulty}" aria-label="Difficulty: {difficulty}">{flames}</span></div></div>
  </div>
  <div class="fy-recipe-card-body">
    <div class="fy-recipe-card-title">
      <div>{html.escape(o["recipe_name"])}</div>
      <img src="{logo_uri}" alt="TDCC-LSH logo">
    </div>
    <div class="fy-field"><i class="fa-solid fa-laptop"></i>
      <div><span>Recipe type</span>{CONTROLLED_VOCABULARY_RECIPE_TYPE[o["recipe_type"]]}</div></div>
    <div class="fy-field"><i class="fa-solid fa-users"></i>
      <div><span>Audience</span>{self._audience_html(o["intended_audience"])}</div></div>
    <div class="fy-field"><i class="fa-solid fa-signal"></i>
      <div><span>Maturity level &amp; indicator</span>{maturity} {self._indicators_html(o["maturity_indicator"])}</div></div>
    <div class="fy-recipe-card-footer">
      {self._origin_html(o)}Cite as <a href="{link}">{ident}</a>
    </div>
  </div>
</div>
"""

    def _json_ld(self, o, site_url):
        data = {
            "@context": {"@vocab": "https://schema.org/", "dct": "http://purl.org/dc/terms/"},
            "@type": ["HowTo", "LearningResource"],
            "@id": o["identifier_link"],
            "name": o["recipe_name"],
            "description": o["recipe_name"],
            "dct:conformsTo": {
                "@id": "https://bioschemas.org/profiles/TrainingMaterial/1.0-RELEASE",
                "@type": "CreativeWork",
            },
            "inLanguage": "en-GB",
            "audience": [{"@type": "Audience",
                          "audienceType": CONTROLLED_VOCABULARY_INTENDED_AUDIENCE[a].split("|")[0]}
                         for a in o["intended_audience"]],
            "isPartOf": [{"@type": "CreativeWork", "@id": site_url, "url": site_url,
                          "name": "FAIRify Recipes"}],
            "learningResourceType": CONTROLLED_VOCABULARY_RECIPE_TYPE[o["recipe_type"]],
            "identifier": {
                "@type": "PropertyValue",
                "name": o["identifier_text"],
                "url": o["identifier_link"],
            },
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "timeRequired": f"PT{o['reading_time_minutes']}M",
        }
        if self._from_fair_cookbook(o):
            data["isBasedOn"] = {"@type": "CreativeWork", "@id": ORIGINAL_SITE,
                                 "url": ORIGINAL_SITE, "name": "The FAIR Cookbook"}
            data["identifier"]["sameAs"] = f"https://identifiers.org/fcb:{o['identifier_text']}"
        # escape '</' so the JSON cannot close the <script> element early
        payload = json.dumps(data).replace("</", "<\\/")
        return f'<script type="application/ld+json">{payload}</script>'

    def run(self):
        env = self.state.document.settings.env
        o = self._clean_options()
        env.temp_data["fairify_recipe_id"] = o["identifier_text"]
        env.temp_data["fairify_recipe"] = o

        site_url = env.config.html_baseurl or ""
        logo_uri = static_uri(env, "images/logo/tdcc-lsh-logo.png")
        markup = self._json_ld(o, site_url) + self._card_html(o, logo_uri)
        return [nodes.raw("", markup, format="html")]


def setup(app):
    app.add_directive("panels_fairplus", PanelFairplus)
    return {"version": "0.2", "parallel_read_safe": True, "parallel_write_safe": True}
