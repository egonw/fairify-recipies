% ============================================================================
% New FAIRify recipe: ${title}
% Created with `make newRecipe` on ${date}.
%
% Lines that start with % are instructions for you. They don't appear on the
% website. Delete each one once you have followed it.
%
%   Preview:  make serve   then open http://127.0.0.1:8000/${html_path}
%   Check:    make check   (must pass before you open a pull request)
%   Guide:    CONTRIBUTING.md
% ============================================================================

% The label below lets other pages link to this recipe with
% {ref}`${label}`. Keep it unique; you don't need to change it.
(${label})=
# ${title}

% ----------------------------------------------------------------------------
% RECIPE OVERVIEW: the card at the top of the page. All options are required.
% The build stops with an error if a value isn't in the allowed list.
%
% identifier_text / identifier_link: what readers cite.
%   - No DOI yet: keep the generated values (the recipe's own web address).
%   - After depositing the recipe in Zenodo (`make PDFs`, see CONTRIBUTING.md):
%       :identifier_text: 10.5281/zenodo.1234567
%       :identifier_link: https://doi.org/10.5281/zenodo.1234567
% difficulty_level:     1 (very easy) to 5 (very hard)
% recipe_type:          background_information, inventory, survey_review,
%                       guidance, technical_guidance, hands_on,
%                       applied_example, perspective
% reading_time_minutes: a whole number
% intended_audience:    one or more, separated by commas: funder,
%                       procurement_officer, principal_investigator,
%                       data_curator, data_engineer, data_manager,
%                       data_scientist, chemoinformatician, bioinformatician,
%                       software_engineer, software_developer,
%                       system_administrator, terminology_manager,
%                       ontologist, data_producer, data_consumer, trainer,
%                       everyone, data_steward
% maturity_level:       0 (not applicable) to 5
% maturity_indicator:   FAIR Data Maturity indicator numbers, separated by
%                       commas, or 0 (not applicable). The numbers are listed
%                       in CONTROLLED_VOCABULARY_MATURITY_INDICATOR in
%                       _ext/global_variables_fairplus.py (8 = DSM-1-H4).
% has_executable_code:  yeah or nope
% recipe_name:          the title, without a colon (:)
% ----------------------------------------------------------------------------
````{panels_fairplus}
:identifier_text: ${identifier_text}
:identifier_link: ${identifier_link}
:difficulty_level: 2
:recipe_type: hands_on
:reading_time_minutes: 15
:intended_audience: data_steward, data_scientist
:maturity_level: 0
:maturity_indicator: 0
:has_executable_code: nope
:recipe_name: ${recipe_name}
````

## Main Objectives

% One or two sentences: what can the reader do after following this recipe?

The main purpose of this recipe is:

> To ...

## Requirements

% What the reader needs to know and have installed. Delete what doesn't apply.

* Skill dependency:
  * ...
* Technical requirements:
  * ...

% ----------------------------------------------------------------------------
% THE STEPS. A hands-on recipe has a section per step; a background recipe a
% section per topic. Useful building blocks (copy, then remove the %):
%
% Code, with the language named so it is highlighted:
%   ```bash
%   curl -s https://www.wikidata.org/wiki/Special:EntityData/Q2270.json
%   ```
%
% A note or a warning:
%   ```{note}
%   Something the reader should not miss.
%   ```
%
% A figure: put the image in an images/ folder next to this file:
%   ```{figure} images/my-screenshot.png
%   ---
%   width: 700px
%   alt: A short description of the image, for screen readers
%   ---
%   The caption shown under the image.
%   ```
%
% A citation: add the BibTeX entry to
% _bibliography/bibliography-faircookbook.bib (check first that it isn't
% there already), then cite it in the text: {footcite}`Willighagen2021`.
% The list under "References" below is generated automatically.
%
% A link to another recipe on this site: {ref}`fcb-identifier-mapping`.
% To a FAIR Cookbook recipe: https://w3id.org/faircookbook/FCB017.
% ----------------------------------------------------------------------------

## Step 1: ...

...

## Step 2: ...

...

## Conclusion

% What the reader has done, and why it matters for FAIR data.

...

### What to read next?

% Links to related recipes, on this site or in the FAIR Cookbook.

* {ref}`fcb-find-identifiers`

## References

% Leave this block as it is: it lists everything cited with {footcite}.

```{footbibliography}
```

## Authors

% One line per author: `Key: contribution, contribution`. Each key must be in
% CONTROLLED_AUTHOR_LIST in _ext/global_variables_fairplus.py (add yourself
% there if needed; see CONTRIBUTING.md). Use CRediT roles, e.g.
% Conceptualization, Writing - Original Draft, Writing - Review & Editing.

````{authors_fairplus}
${authors}
````

## License

% CC-BY-4.0 unless there is a reason to choose CC0-1.0.

````{license_fairplus}
CC-BY-4.0
````
