# FAIRify Recipes

```{raw} html
<div class="fy-hero">
  <div>
    <p class="fy-hero-kicker">TDCC-LSH project</p>
    <p class="fy-hero-title">Recipes for making metabolomics data FAIR</p>
    <p>Hands-on guides to identifiers, chemical structures and Wikidata,
    collected for the FAIRify project.</p>
  </div>
</div>
```

These recipes support
[FAIRify](https://tdcc.nl/lsh/projects/fairify/), a project of the
[Thematic Digital Competence Centre Life Sciences & Health (TDCC-LSH)](https://tdcc.nl/).
FAIRify's full title is *FAIRify your metabolomics data: achieving convergence
on standards for reuse-ready data and workflows*. In FAIRify, the Netherlands
metabolomics community works on shared processes that converge on FAIR
standards for metabolomics. The project uses those processes to FAIRify
high-priority metabolomics data. It also aims to start a culture of FAIR data
creation and stewardship in metabolomics research. Other omics fields should be
able to reuse the processes once the project ends.

The project runs from 1 August 2025 to 31 July 2027. Prof. dr. Thomas
Hankemeier (Leiden University) leads it.

## The recipes

The recipes on this site come from
[The FAIR Cookbook](https://faircookbook.elixir-europe.org/)
{footcite}`RoccaSerra2023FAIRCookbook`. They are the
recipes written by Egon Willighagen, alone or with co-authors. They cover
identifiers for chemical structures and datasets, and how to link them in
Wikidata.

`````{grid} 1 1 2 2
:gutter: 3

````{grid-item-card} Findability
:link: content/recipes/findability
:link-type: doc

Identifiers for things, chemical structures and datasets:

- {doc}`content/recipes/findability/identifiers`
- {doc}`content/recipes/infrastructure/chemical-identities`
- {doc}`content/recipes/infrastructure/iupac-names`
- {doc}`content/recipes/findability/registeringDatasets`
````

````{grid-item-card} Interoperability
:link: content/recipes/interoperability
:link-type: doc

Linking identifiers between databases:

- {doc}`content/recipes/interoperability/registering-swisslipids-identifiers`
- {doc}`content/recipes/interoperability/identifier-mapping`
````
`````

## About this site

This site is a FAIRify-branded copy of part of
[The FAIR Cookbook](https://faircookbook.elixir-europe.org/)
{footcite}`RoccaSerra2023FAIRCookbook`, which was written in the
[FAIRplus](https://fairplus-project.eu/) project and is now maintained by
ELIXIR. Each recipe keeps its original authors, its FAIR
Cookbook identifier (for example FCB006) and its
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licence. When you
cite a recipe, please use its FAIR Cookbook identifier, which you can find in
the recipe overview at the top of each page.

### Responsible institutions

- Leiden University: Leiden Academic Centre for Drug Research (LACDR), MAC, Faculty of Science
- Maastricht University: BiGCaT / NUTRIM
- Wageningen University & Research: Plant Sciences & Bioinformatics
- Vrije Universiteit Amsterdam: Chemistry and Pharmaceutical Sciences
- Radboud University Medical Center: TML, Department of Human Genetics
- Utrecht University: Faculty of Veterinary Medicine
- Amsterdam University Medical Center: Genetic Metabolic Diseases
- University of Groningen: Groningen Research Institute of Pharmacy
- Health-RI / Benelux Metabolomics Centre
- TNO: Digital Health Innovations
- GO FAIR Foundation

## References

```{footbibliography}
```

```{toctree}
:hidden:
:caption: Recipes
:numbered:
:maxdepth: 2

content/recipes/findability
content/recipes/interoperability
```
