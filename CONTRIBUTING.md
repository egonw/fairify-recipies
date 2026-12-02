# Contributing a recipe

Thank you for writing a recipe for FAIRify Recipes. A recipe is one Markdown
page. It explains a single task for making data FAIR, for example how to mint
an identifier or how to register a dataset. This guide covers how to add one.

In short:

1. Run `make newRecipe`. It creates the recipe file from a template and adds
   the recipe to the menu.
2. Fill in the recipe overview, the text, the authors and the licence,
   following the instructions in the file.
3. Run `make check` and fix any warnings.
4. Open a pull request.

## Before you start

You need git, `make` and the Sphinx packages listed in the
[README](README.md#build-and-preview-locally). Then check that the site
builds:

```bash
make serve
```

Open <http://127.0.0.1:8000/>. Run `make serve` again after each change to see
the result.

## 1. Create the recipe file

Run:

```bash
make newRecipe
```

It asks for three things:

- **The title** of the recipe, for example *Registering metabolites in
  Wikidata*.
- **The chapter**: `findability` (identifiers, metadata, registering data so
  that it can be found) or `interoperability` (linking and mapping
  identifiers, standards, vocabularies).
- **Your author key**: your entry in the author list in
  [_ext/global_variables_fairplus.py](_ext/global_variables_fairplus.py). If
  your `git config user.name` matches a name in that list, this is filled in
  for you. If you are not in the list yet, add yourself first (see
  [Authors](#authors) below).

You can also give the answers on the command line:

```bash
make newRecipe TITLE="Registering metabolites in Wikidata" CHAPTER=findability AUTHOR=Egon
```

The file name is made from the title, for example
`content/recipes/findability/registering-metabolites-in-wikidata.md`. Add
`RECIPE=<name>` to choose a shorter one.

`make newRecipe` does three things:

- It writes the recipe file, with every section a recipe needs and your name
  under Authors. The file contains instructions in lines that start with `%`.
  These are comments: they don't appear on the website. Follow them, then
  delete them.
- It adds the recipe to the chapter's table of contents, so it appears in
  the menu.
- It adds the recipe to the chapter's card on the home page.

Run `make serve` and open the address the command prints to see the new
recipe. It builds as it is, so you can preview your changes as you write.

The rest of this section explains the parts of a recipe in more detail.

**The label** above the title, for example
`(fairify-registering-metabolites-in-wikidata)=`, lets other pages link to the
recipe with `` {ref}`fairify-registering-metabolites-in-wikidata` ``. It must
be unique on the site. `make newRecipe` starts it with `fairify-`, so it can't
clash with the `fcb-` labels of the recipes copied from the FAIR Cookbook.

**The title** (`# ...`) is the only level-1 heading in the file. It is what
the menu shows.

### The recipe overview

The `panels_fairplus` block draws the "Recipe overview" card at the top of the
page and adds machine-readable (Bioschemas) metadata. Every option is
required. If a value is not in the allowed list, the build stops with an error
that names the option.

| Option | Allowed values |
|--------|----------------|
| `identifier_text` | the recipe's identifier as shown to readers (see below) |
| `identifier_link` | a link that starts with `http://` or `https://` (see below) |
| `difficulty_level` | `1` (very easy) to `5` (very hard) |
| `recipe_type` | `background_information`, `inventory`, `survey_review`, `guidance`, `technical_guidance`, `hands_on`, `applied_example`, `perspective` |
| `reading_time_minutes` | a whole number above 0 |
| `intended_audience` | one or more, separated by commas: `funder`, `procurement_officer`, `principal_investigator`, `data_curator`, `data_engineer`, `data_manager`, `data_scientist`, `chemoinformatician`, `bioinformatician`, `software_engineer`, `software_developer`, `system_administrator`, `terminology_manager`, `ontologist`, `data_producer`, `data_consumer`, `trainer`, `everyone`, `data_steward` |
| `maturity_level` | `0` (not applicable) to `5` |
| `maturity_indicator` | one or more numbers separated by commas, each standing for a [FAIR Data Maturity](https://w3id.org/Data-Maturity/) indicator; `0` means not applicable. The numbers are listed in `CONTROLLED_VOCABULARY_MATURITY_INDICATOR` in [_ext/global_variables_fairplus.py](_ext/global_variables_fairplus.py). For example, `8` is DSM-1-H4. |
| `has_executable_code` | `yeah` or `nope` |
| `recipe_name` | the recipe title, without a colon (`:`) |

The allowed values are defined in
[_ext/global_variables_fairplus.py](_ext/global_variables_fairplus.py).

**The identifier.** Readers are asked to cite a recipe by its identifier, so
use one that will last:

- If the recipe is also published in the FAIR Cookbook, use its FCB number,
  for example `:identifier_text: FCB080` and
  `:identifier_link: https://w3id.org/faircookbook/FCB080`. The card then says
  the recipe was first published in the FAIR Cookbook.
- If the recipe has a DOI, for example after you deposit it in Zenodo, use the
  DOI as the text and `https://doi.org/...` as the link.
- Otherwise, until the recipe has a persistent identifier, use the address of
  the recipe page on the published site as the link, and the file name as the
  text. `make newRecipe` fills these in for you. It works out the site's
  address from the repository's GitHub remote, or from `FAIRIFY_BASEURL` if
  that is set. If it can't, it writes an `example.org` placeholder and tells
  you so; replace it once the site is online.

### Writing the body

Recipes are written in [MyST Markdown](https://myst-parser.readthedocs.io/),
which is Markdown plus some extra blocks. Hands-on recipes usually have a
section per step. Background recipes usually have a section per topic.
Whichever you write, end with **Conclusion**, **References**, **Authors** and
**License**, in that order.

Useful blocks:

**Code**: name the language so it is highlighted:

````markdown
```python
print("hello")
```
````

**Notes and warnings**:

````markdown
```{note}
Something the reader should not miss.
```
````

**Tabs**, for example for a table of inputs and outputs next to the
requirements:

`````markdown
````{tab-set}
```{tab-item} Inputs and outputs
| Task | Input | Output |
|------|-------|--------|
| ...  | ...   | ...    |
```
```{tab-item} Requirements
* Groovy
```
````
`````

**Figures**: put image files in an `images/` folder next to the recipe:

````markdown
```{figure} images/my-screenshot.png
---
width: 700px
name: my-screenshot
alt: A short description of the image for screen readers
---
The caption shown under the image.
```
````

**Diagrams**: Mermaid diagrams are drawn in the reader's browser. Write
`&gt;` for `>` inside the diagram (see `identifier-mapping.md` for a full
example):

````markdown
```{raw} html
<figure class="fy-mermaid">
<pre class="mermaid">
graph LR
  A[Dataset] --&gt; B[Wikidata]
</pre>
<figcaption>The caption.</figcaption>
</figure>
```
````

**Links**:

- To another recipe on this site, use its label:
  `` {ref}`fcb-identifier-mapping` ``, or `[link text](fcb-identifier-mapping)`.
- To a FAIR Cookbook recipe that is not on this site, use its permanent
  address, for example `https://w3id.org/faircookbook/FCB017`.

### References

References are kept in BibTeX format in
[_bibliography/bibliography-faircookbook.bib](_bibliography/bibliography-faircookbook.bib).

1. Search the file for the DOI first, because the reference may already be
   there.
2. If it is not, add an entry at the end of the file with a key that is not
   used yet, such as `Smith2024Metabolites`. You can get BibTeX for most DOIs
   with:

   ```bash
   curl -sL -H "Accept: application/x-bibtex" https://doi.org/10.xxxx/yyyy
   ```

   Then replace the generated key with your own.
3. Cite it in the text with `` {footcite}`Smith2024Metabolites` ``.

The `footbibliography` block under **References** lists everything the recipe
cites, numbered in order of use.

### Authors

The `authors_fairplus` block lists the authors as `Key: contribution`, one per
line. Several contributions can be separated by commas:

`````markdown
````{authors_fairplus}
Egon: Writing - Original Draft, Conceptualization
Philippe: Writing - Review & Editing
````
`````

For contributions, use the [CRediT](https://credit.niso.org/) roles, for
example *Conceptualization*, *Writing - Original Draft* or *Writing - Review &
Editing*.

Each key must appear in `CONTROLLED_AUTHOR_LIST` in
[_ext/global_variables_fairplus.py](_ext/global_variables_fairplus.py). If you
are not in that list yet, add yourself in alphabetical order:

```python
"Jane" : { "github_handle" : "janedoe", "name" : "Jane Doe", "orcid" : "0000-0000-0000-0000", "affiliation" : "Leiden University", "type_of_affiliation" : "academia", "elixir_node" : "NL" },
```

- `github_handle` shows your GitHub avatar. `orcid` adds an ORCID link. Leave
  either one empty (`""`) if you don't have it.
- `type_of_affiliation` must be `academia`, `efpia` (pharmaceutical industry)
  or `sme` (small or medium enterprise).
- `elixir_node` adds an ELIXIR node logo, for example `NL`. Leave it empty if
  it doesn't apply.
- Use a key that is not taken yet. If your first name is taken, use your full
  name, for example `JaneDoe`.

### Licence

Use `CC-BY-4.0` unless there is a reason not to. The other option is
`CC0-1.0`.

### RDMkit and FAIRsharing panels (optional)

FAIR Cookbook recipes can end with cards that link to related
[RDMkit](https://rdmkit.elixir-europe.org/) pages and
[FAIRsharing](https://fairsharing.org/) records:

``````markdown
`````{grid} 1 1 3 3
:gutter: 2

````{grid-item}
```{rdmkit_panel}
```
````

````{grid-item}
```{fairsharing_panel}
```
````
`````
``````

These cards are looked up by FAIR Cookbook number, in the two mapping files in
[_static/](_static/). A recipe without an FCB number gets no cards, so leave
the block out of new recipes.

## 2. Add the recipe to a chapter

`make newRecipe` already does this. If you created the file another way, or
want to move a recipe to another chapter, do it by hand. A recipe only
appears in the menu once it is listed on a chapter page. Add the file's path,
without `.md`, to the `toctree` block in
[content/recipes/findability.md](content/recipes/findability.md) or
[content/recipes/interoperability.md](content/recipes/interoperability.md).
The path is relative to the chapter page:

````markdown
```{toctree}
:maxdepth: 1

findability/identifiers
findability/registering-metabolites-in-wikidata
```
````

Also add the recipe to the chapter's card on the home page
([index.md](index.md)):

```markdown
- {doc}`content/recipes/findability/registering-metabolites-in-wikidata`
```

**For a new chapter**, for example *Reusability*:

1. Create `content/recipes/reusability.md` with a title, a short
   introduction and a `toctree`. Copy one of the existing chapter pages.
2. Add `content/recipes/reusability` to the `toctree` at the end of
   [index.md](index.md).
3. Add a card for it to the grid on the home page, with a `:link:` to the
   chapter page and a list of `{doc}` links, like the existing cards.
   `make newRecipe` then also offers the new chapter.

## 3. Check your recipe

```bash
make check
```

This build treats warnings as errors, the same as the build that runs on
GitHub, which won't publish the site while there are warnings. Common
warnings:

| Message | Cause |
|---------|-------|
| `panels_fairplus: ...` | an overview option is missing or not in the allowed list |
| `The author '...' is not registered in the CONTROLLED_AUTHOR_LIST` | add the author to `_ext/global_variables_fairplus.py` |
| `could not find bibtex key "..."` | the citation key is misspelled, or not in the `.bib` file |
| `document isn't included in any toctree` | add the recipe to a chapter page |
| `cross-reference target not found` | the label or `#anchor` in a link doesn't exist |
| `duplicate label` | the label at the top of the recipe is already in use |

Then run `make serve` and read the page in the browser. Check the overview
card, the figures, the references and the authors table.

## 4. Open a pull request

1. Create a branch: `git switch -c recipe/registering-metabolites`.
2. Commit the recipe and any images, plus your changes to the chapter page,
   `index.md`, the `.bib` file and the author list.
3. Push the branch and open a pull request on GitHub.

The GitHub workflow builds the site for every pull request. Once the pull
request is merged into `main`, the recipe is published automatically.

## 5. Get a DOI from Zenodo (optional)

A DOI gives the recipe a permanent identifier that readers can cite. To get
one, deposit a PDF of the recipe in [Zenodo](https://zenodo.org/).
`make PDFs` makes the PDF. It has a title block with the authors, their ORCIDs
and affiliations, the licence, the version and the date. It needs Chromium
(Debian package `chromium`).

1. Make a first PDF to check how the recipe looks on paper:

   ```bash
   make PDFs RECIPE=registering-metabolites-in-wikidata
   ```

   The PDF is written to `_build/pdf/registering-metabolites-in-wikidata.pdf`.
   Running `make PDFs` without `RECIPE` makes a PDF of every recipe.

2. In Zenodo, start a **New upload**. Under *Digital Object Identifier*, say
   that you don't have a DOI yet and click **Get a DOI now!**. Zenodo reserves
   a DOI, such as `10.5281/zenodo.1234567`. It only becomes active when you
   publish the upload.

3. Make the final PDF with the reserved DOI and a version number. Set
   `FAIRIFY_BASEURL` as well, so that the PDF links to the online recipe and
   to the other recipes it mentions:

   ```bash
   make PDFs RECIPE=registering-metabolites-in-wikidata \
       DOI=10.5281/zenodo.1234567 VERSION=1.0 \
       FAIRIFY_BASEURL=https://<owner>.github.io/<repo>/
   ```

4. Upload that PDF to Zenodo and fill in the form:
   - **Resource type:** for example *Lesson*.
   - **Title:** the recipe title.
   - **Creators:** the authors from the recipe, with their ORCIDs and
     affiliations, as on the first page of the PDF.
   - **Licence:** Creative Commons Attribution 4.0 International, or CC0 if
     the recipe uses `CC0-1.0`.
   - **Version:** the same `VERSION` you used in step 3.
   - **Related works:** the online recipe page (*is variant form of*). For a
     recipe that came from the FAIR Cookbook, also add its
     `https://w3id.org/faircookbook/FCB...` address (*is derived from*).
   - It helps to add the recipe to the FAIRify community in Zenodo, if the
     project has one.

   Then publish.

5. Put the DOI in the recipe's `panels_fairplus` block, so that the website
   tells readers to cite it:

   ```text
   :identifier_text: 10.5281/zenodo.1234567
   :identifier_link: https://doi.org/10.5281/zenodo.1234567
   ```

   Commit this change in a pull request.

When the recipe changes later, make a new PDF with a higher `VERSION`. Upload
it to Zenodo as a **new version** of the same record, so that every version
gets its own DOI and the record's concept DOI always points to the latest
one.
