# FAIRify Recipes - build and preview the site.
#
#   make html      build the site into _build/html
#   make serve     build, then serve it on http://localhost:$(PORT)/
#   make check     strict build (warnings are errors), as in CI
#   make linkcheck check external links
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

.PHONY: html serve check linkcheck mappings clean help

help:
	@sed -n '3,9p' Makefile | sed 's/^# //'

html:
	$(SPHINXBUILD) -b html $(SPHINXOPTS) . $(BUILDDIR)/html

serve: html
	@echo "Serving FAIRify Recipes at http://$(HOST):$(PORT)/  (Ctrl-C to stop)"
	$(PYTHON) -m http.server $(PORT) --bind $(HOST) --directory $(BUILDDIR)/html

check:
	$(SPHINXBUILD) -b html -W --keep-going -n -E $(SPHINXOPTS) . $(BUILDDIR)/html

linkcheck:
	$(SPHINXBUILD) -b linkcheck $(SPHINXOPTS) . $(BUILDDIR)/linkcheck

mappings:
	curl -fsSL -o _static/faircookbook_rdmkit_mapping.yml $(RDMKIT_MAPPING)

clean:
	rm -rf $(BUILDDIR)
