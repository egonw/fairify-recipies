# FAIRify Recipes - build and preview the site.
#
#   make html      build the site into _build/html
#   make serve     build, then serve it on http://localhost:$(PORT)/
#   make check     strict build (warnings are errors), as in CI
#   make linkcheck check external links
#   make newRecipe start a new recipe from the template; TITLE=, CHAPTER=,
#                  AUTHOR= and RECIPE= (file name) are asked for if not given
#   make PDFs      make a PDF of every recipe in _build/pdf/ (e.g. for Zenodo);
#                  RECIPE=<name> for one recipe, DOI=<doi> to print a reserved DOI
#   make mappings  refresh the RDMkit / FAIRsharing mappings from upstream
#   make clean     remove _build/
#
# Locally this uses the Debian packages (python3-sphinx, python3-myst-parser,
# python3-sphinx-book-theme, ...); see README.md. In CI, requirements.txt is
# installed with pip instead.

PYTHON      ?= python3
SPHINXBUILD ?= $(PYTHON) -m sphinx
SPHINXOPTS  ?=
BUILDDIR    ?= _build
PORT        ?= 8000
HOST        ?= 127.0.0.1

RDMKIT_MAPPING      = https://raw.githubusercontent.com/elixir-europe/faircookbook-rdmkit/main/faircookbook_rdmkit_mapping.yml

.PHONY: html serve check linkcheck newRecipe PDFs mappings clean help

help:
	@sed -n '3,12p' Makefile | sed 's/^# //'

# Sphinx only copies _static/ when it writes pages, and then does not
# overwrite changed files: start _static/ afresh and write all pages (-a)
html:
	rm -rf $(BUILDDIR)/html/_static
	$(SPHINXBUILD) -b html -a $(SPHINXOPTS) . $(BUILDDIR)/html

serve: html
	@echo "Serving FAIRify Recipes at http://$(HOST):$(PORT)/  (Ctrl-C to stop)"
	$(PYTHON) -m http.server $(PORT) --bind $(HOST) --directory $(BUILDDIR)/html

check:
	rm -rf $(BUILDDIR)/html/_static
	$(SPHINXBUILD) -b html -W --keep-going -n -E $(SPHINXOPTS) . $(BUILDDIR)/html

linkcheck:
	$(SPHINXBUILD) -b linkcheck $(SPHINXOPTS) . $(BUILDDIR)/linkcheck

# e.g. make newRecipe TITLE="Registering metabolites in Wikidata" CHAPTER=findability AUTHOR=Egon
newRecipe:
	TITLE="$(TITLE)" CHAPTER="$(CHAPTER)" AUTHOR="$(AUTHOR)" RECIPE="$(RECIPE)" \
	FAIRIFY_BASEURL="$(FAIRIFY_BASEURL)" $(PYTHON) scripts/new_recipe.py

# e.g. make PDFs RECIPE=iupac-names DOI=10.5281/zenodo.1234567 VERSION=1.0
PDFs: html
	DOI="$(DOI)" VERSION="$(VERSION)" FAIRIFY_BASEURL="$(FAIRIFY_BASEURL)" $(PYTHON) scripts/recipe_pdf.py \
		--html-dir $(BUILDDIR)/html --out-dir $(BUILDDIR)/pdf $(RECIPE)

mappings:
	curl -fsSL -o _static/faircookbook_rdmkit_mapping.yml $(RDMKIT_MAPPING)

clean:
	rm -rf $(BUILDDIR)
