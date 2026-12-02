#!/usr/bin/env python3
"""Start a new FAIRify recipe from the template (`make newRecipe`).

The script writes one Markdown file, content/recipes/<chapter>/<name>.md,
from scripts/templates/recipe.md. The file has the full recipe structure,
with instructions in %-comments that don't appear on the website. It then
adds the recipe to the chapter's table of contents and to the chapter's card
on the home page, so that it shows up in the menu straight away.

Usage (normally through make):

    make newRecipe
    make newRecipe TITLE="Registering metabolites in Wikidata" CHAPTER=findability AUTHOR=Egon

Values that are not given are asked for, when run in a terminal.
Uses only the Python standard library.
"""
import argparse
import datetime
import os
import re
import subprocess
import sys
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
RECIPES = ROOT / "content" / "recipes"
TEMPLATE = Path(__file__).resolve().parent / "templates" / "recipe.md"
INDEX = ROOT / "index.md"

sys.path.insert(0, str(ROOT / "_ext"))
from global_variables_fairplus import CONTROLLED_AUTHOR_LIST  # noqa: E402


def fail(message):
    sys.exit(f"newRecipe: {message}")


def interactive():
    return sys.stdin.isatty()


def ask(question, default=""):
    suffix = f" [{default}]" if default else ""
    try:
        answer = input(f"{question}{suffix}: ").strip()
    except EOFError:
        answer = ""
    return answer or default


# -- choices ------------------------------------------------------------------

def chapters():
    """Chapter pages: content/recipes/<chapter>.md with a toctree."""
    return sorted(p.stem for p in RECIPES.glob("*.md") if "{toctree}" in p.read_text(encoding="utf-8"))


def slugify(title):
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug[:60].rstrip("-")


def author_for_git_user():
    try:
        name = subprocess.run(["git", "-C", str(ROOT), "config", "user.name"],
                              capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""
    for key, info in CONTROLLED_AUTHOR_LIST.items():
        if name and info["name"].lower() == name.lower():
            return key
    return ""


def site_base_url():
    """The published site's URL: FAIRIFY_BASEURL, or derived from a GitHub remote."""
    if os.environ.get("FAIRIFY_BASEURL"):
        return os.environ["FAIRIFY_BASEURL"].rstrip("/") + "/"
    try:
        remote = subprocess.run(["git", "-C", str(ROOT), "remote", "get-url", "origin"],
                                capture_output=True, text=True).stdout.strip()
    except OSError:
        remote = ""
    match = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(\.git)?$", remote)
    if match:
        return f"https://{match.group(1).lower()}.github.io/{match.group(2)}/"
    return ""


# -- registering the recipe in the chapter and on the home page ---------------

def add_to_toctree(chapter, entry):
    page = RECIPES / f"{chapter}.md"
    text = page.read_text(encoding="utf-8")
    match = re.search(r"(^(`{3,})\{toctree\}.*?\n)(^\2\s*$)", text, re.S | re.M)
    if not match:
        return False
    body = match.group(1)
    if not body.endswith("\n"):
        body += "\n"
    page.write_text(text[:match.start()] + body + entry + "\n" + match.group(3) + text[match.end():],
                    encoding="utf-8")
    return True


def add_to_home_page(chapter, doc):
    """Add the recipe to the list in the chapter's card on the home page."""
    text = INDEX.read_text(encoding="utf-8")
    card = re.search(r"^:link: content/recipes/" + re.escape(chapter) + r"\s*$(.*?)^`{3,}\s*$",
                     text, re.S | re.M)
    if not card:
        return False
    items = list(re.finditer(r"^- \{doc\}`[^`]+`[ \t]*$", card.group(1), re.M))
    if not items:
        return False
    at = card.start(1) + items[-1].end()
    INDEX.write_text(text[:at] + f"\n- {{doc}}`{doc}`" + text[at:], encoding="utf-8")
    return True


# -- main ---------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--title", default=os.environ.get("TITLE", ""), help="the recipe title")
    parser.add_argument("--chapter", default=os.environ.get("CHAPTER", ""),
                        help=f"chapter: {', '.join(chapters())}")
    parser.add_argument("--author", default=os.environ.get("AUTHOR", ""),
                        help="author key from CONTROLLED_AUTHOR_LIST (default: matched to git user.name)")
    parser.add_argument("--name", default=os.environ.get("RECIPE", ""),
                        help="file name without .md (default: made from the title)")
    args = parser.parse_args()

    # title
    title = " ".join(args.title.split())
    if not title and interactive():
        title = " ".join(ask("Recipe title").split())
    if not title:
        fail('give a title, e.g. make newRecipe TITLE="Registering metabolites in Wikidata"')

    # chapter
    known = chapters()
    chapter = args.chapter
    if not chapter and interactive():
        chapter = ask(f"Chapter ({', '.join(known)})", known[0] if known else "")
    if chapter not in known:
        fail(f"unknown chapter '{chapter}'; choose one of: {', '.join(known)}")

    # author
    author = args.author or author_for_git_user()
    if interactive() and not args.author:
        author = ask("Your author key in _ext/global_variables_fairplus.py", author)
    if author not in CONTROLLED_AUTHOR_LIST:
        fail(f"author '{author}' is not in CONTROLLED_AUTHOR_LIST in _ext/global_variables_fairplus.py.\n"
             "Add yourself there first (see 'Authors' in CONTRIBUTING.md), then run this again with "
             "AUTHOR=<your key>.")

    # file name and label
    name = args.name.removesuffix(".md") or slugify(title)
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        fail(f"'{name}' is not a good file name; use lower-case letters, digits and hyphens")
    md_path = RECIPES / chapter / f"{name}.md"
    if md_path.exists():
        fail(f"{md_path.relative_to(ROOT)} already exists")
    label = f"fairify-{name}"
    for existing in RECIPES.rglob("*.md"):
        if f"({label})=" in existing.read_text(encoding="utf-8"):
            fail(f"the label '{label}' is already used in {existing.relative_to(ROOT)}; choose another NAME")

    # identifier: the recipe's own web address until it has a DOI
    rel_html = f"content/recipes/{chapter}/{name}.html"
    base = site_base_url()
    identifier_link = (base or "https://example.org/replace-with-the-site-address/") + rel_html

    recipe_name = title.replace(":", " -")
    text = Template(TEMPLATE.read_text(encoding="utf-8")).safe_substitute(
        title=title,
        date=datetime.date.today().isoformat(),
        html_path=rel_html,
        label=label,
        identifier_text=name,
        identifier_link=identifier_link,
        recipe_name=recipe_name,
        authors=f"{author}: Writing - Original Draft",
    )
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(text, encoding="utf-8")
    print(f"Created {md_path.relative_to(ROOT)}")

    toc_entry = f"{chapter}/{name}"
    if add_to_toctree(chapter, toc_entry):
        print(f"Added it to the table of contents in content/recipes/{chapter}.md")
    else:
        print(f"NOTE: add '{toc_entry}' to the toctree in content/recipes/{chapter}.md yourself")
    doc = f"content/recipes/{chapter}/{name}"
    if add_to_home_page(chapter, doc):
        print(f"Added it to the {chapter} card on the home page (index.md)")
    else:
        print(f"NOTE: add '- {{doc}}`{doc}`' to the {chapter} card in index.md yourself")

    if not base:
        print("NOTE: the site address is not known yet (no GitHub remote, FAIRIFY_BASEURL not set), so\n"
              "      identifier_link in the recipe overview is a placeholder; replace it later.")
    if ":" in title:
        print("NOTE: recipe_name may not contain ':', so it uses ' -' instead; edit it if you like.")
    print(f"\nNext: edit the file, then run 'make serve' and open http://127.0.0.1:8000/{rel_html}")


if __name__ == "__main__":
    main()
