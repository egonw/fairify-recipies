# FAIRify Recipes

A small website of FAIR data recipes for
[FAIRify](https://tdcc.nl/lsh/projects/fairify/), a project of the
Thematic Digital Competence Centre Life Sciences & Health (TDCC-LSH). It is a
TDCC-LSH branded copy of part of
[The FAIR Cookbook](https://faircookbook.elixir-europe.org/) (FAIRplus /
ELIXIR, [source](https://github.com/FAIRplus/the-fair-cookbook)). It keeps
only the recipes written by Egon Willighagen, alone or with co-authors:

| ID | Recipe | Source file |
|----|--------|-------------|
| FCB006 | Unique, persistent identifiers | `content/recipes/findability/identifiers.md` |
| FCB007 | InChI and SMILES identifiers for chemical structures | `content/recipes/infrastructure/chemical-identities.md` |
| FCB080 | Creating InChIKeys for IUPAC names | `content/recipes/infrastructure/iupac-names.md` |
| FCB060 | Registering datasets in Wikidata | `content/recipes/findability/registeringDatasets.md` |
| FCB085 | Registering SwissLipids identifiers in Wikidata | `content/recipes/interoperability/registering-swisslipids-identifiers.md` |
| FCB016 | Interlinking data from different sources | `content/recipes/interoperability/identifier-mapping.md` |

## Build and preview locally

The site is built with plain [Sphinx](https://www.sphinx-doc.org/) and
[MyST](https://myst-parser.readthedocs.io/). On Debian 13 (trixie) or newer,
install the dependencies from Debian:

```bash
sudo apt install make python3-sphinx python3-myst-parser python3-sphinx-book-theme \
  python3-sphinxcontrib.bibtex python3-sphinx-sitemap python3-sphinx-copybutton \
  python3-sphinx-togglebutton python3-sphinx-design python3-yaml
```

Then build the site and serve it:

```bash
make serve          # builds into _build/html and serves http://127.0.0.1:8000/
make serve PORT=9000
```

Other targets:

- `make html`: build only.
- `make check`: strict build in which warnings are errors, as in CI.
- `make linkcheck`: check external links.
- `make newRecipe`: start a new recipe from
  [scripts/templates/recipe.md](scripts/templates/recipe.md) and add it to
  the menu. It asks for the title, chapter and author, or takes `TITLE=`,
  `CHAPTER=`, `AUTHOR=` and `RECIPE=` (file name). See
  [CONTRIBUTING.md](CONTRIBUTING.md#1-create-the-recipe-file).
- `make PDFs`: make a PDF of each recipe in `_build/pdf/`, for example to
  deposit in Zenodo for a DOI. `RECIPE=<file name>` makes one recipe, and
  `DOI=`, `VERSION=` and `FAIRIFY_BASEURL=` are printed in its title block.
  This target also needs `sudo apt install chromium python3-bs4 python3-lxml`. See
  [CONTRIBUTING.md](CONTRIBUTING.md#5-get-a-doi-from-zenodo-optional).
- `make mappings`: refresh the RDMkit mapping from upstream.
- `make clean`: remove `_build/`.

On other systems, `pip install -r requirements.txt` in a virtual environment
gives you the same versions. `make PDFs` also needs Chromium or Google Chrome,
and `beautifulsoup4` and `lxml`.

## Publish on GitHub Pages

The workflow [.github/workflows/pages.yml](.github/workflows/pages.yml) runs
`make check` on every push and pull request. Pushes to `main` are also
deployed to GitHub Pages. To set this up:

1. Push this directory to a GitHub repository, with `main` as the default
   branch.
2. In the repository, go to **Settings → Pages → Build and deployment** and
   set **Source** to **GitHub Actions**.
3. Push to `main`, or run the workflow by hand from the **Actions** tab. The
   site appears at `https://<owner>.github.io/<repo>/`.

The workflow passes the Pages URL to the build. The build uses it for the
sitemap and the recipe metadata, and also turns on the repository, issue and
edit buttons. For a local build that has those links, set the variables
yourself:

```bash
FAIRIFY_REPOSITORY=owner/repo FAIRIFY_BASEURL=https://owner.github.io/repo/ make html
```

## Layout

```
conf.py                 Sphinx configuration (branding, extensions)
index.md                home page
content/recipes/        the recipes, and the Findability and Interoperability chapter pages
_ext/                   recipe directives, ported from the FAIR Cookbook
_static/css/fairify.css TDCC-LSH branding (navy #183d76, purple #50267d, yellow #fedb00)
_static/images/logo/    TDCC-LSH logo, favicon, partner logos
_bibliography/          BibTeX references (from the FAIR Cookbook)
scripts/new_recipe.py   make newRecipe: new recipe from scripts/templates/recipe.md
scripts/recipe_pdf.py   make PDFs: recipe page -> print HTML -> PDF (headless Chromium)
scripts/pdf/            print stylesheet for the PDFs
```

To add a recipe, run `make newRecipe`. [CONTRIBUTING.md](CONTRIBUTING.md)
describes the whole process, from the first draft to getting a DOI.

## Changes from the FAIR Cookbook

- The site is built with Sphinx 8 and MyST 4 instead of Jupyter Book 0.10.
  Jupyter Book 0.10 needs Python 3.9 or older, and Debian does not package it.
- The `sphinx-panels` syntax (`panels`, `tabbed`) is replaced with the
  `sphinx-design` equivalents (`grid`, `tab-set`).
- The recipe overview card, the RDMkit panel and the FAIRsharing panel were
  rewritten without `sphinx-panels`, with TDCC-LSH styling.
- The Mermaid diagram is drawn in the browser by the bundled `mermaid.min.js`,
  so Node.js is not needed.
- Links to FAIR Cookbook recipes that are not on this site now point to their
  permanent `w3id.org/faircookbook/FCBxxx` addresses.
- Some broken anchors and a footnote in the source recipes are fixed.

## Licence and credits

The recipes are © their authors, as listed on each recipe, and licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). They were first
published in The FAIR Cookbook. Please cite recipes by their FAIR Cookbook
identifiers. The TDCC and TDCC-LSH logos belong to TDCC.
