#!/usr/bin/env python3
"""Make a PDF of a FAIRify recipe, for example to deposit it in Zenodo.

The script takes a recipe page from the HTML build (_build/html) and turns it
into a print version. It:

* adds a title block with the authors (with ORCID and affiliation), the
  licence, the date and the version, and optionally a (reserved) DOI;
* removes the site navigation, section numbers and "#" heading links;
* opens all dropdowns and lays out tabs one after another;
* makes links to other pages absolute.

Headless Chromium then prints it to PDF. Chromium also runs the page's
JavaScript, so Mermaid diagrams and icons render as on the website.

Usage (normally through make, after `make html`):

    python3 scripts/recipe_pdf.py                      # all recipes
    python3 scripts/recipe_pdf.py iupac-names          # one recipe, by file name
    python3 scripts/recipe_pdf.py content/recipes/infrastructure/iupac-names.md \
        --doi 10.5281/zenodo.1234567                   # with a reserved DOI

Requirements: python3-bs4, python3-lxml and chromium (Debian packages).
"""
import argparse
import datetime
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    from bs4 import BeautifulSoup
except ImportError:
    sys.exit("recipe_pdf: BeautifulSoup is missing; install the Debian package python3-bs4")

ROOT = Path(__file__).resolve().parent.parent
RECIPES = ROOT / "content" / "recipes"
PRINT_CSS = Path(__file__).resolve().parent / "pdf" / "recipe-print.css"

sys.path.insert(0, str(ROOT / "_ext"))
from global_variables_fairplus import CONTROLLED_AUTHOR_LIST  # noqa: E402

LICENSES = {
    "CC-BY-4.0": ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
    "CC0-1.0": ("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/"),
}
BROWSERS = ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable"]
# JavaScript the print version needs: icons, Mermaid diagrams; nothing else
KEEP_SCRIPTS = ("fontawesome.js", "mermaid.min.js", "fairify.js")


def fail(message):
    sys.exit(f"recipe_pdf: {message}")


# -- finding recipes ----------------------------------------------------------

def all_recipes():
    return sorted(p for p in RECIPES.glob("*/*.md") if "{panels_fairplus}" in p.read_text(encoding="utf-8"))


def resolve_recipe(name):
    """Accept a path to the .md file, or just its file name (with or without .md)."""
    path = Path(name)
    if path.suffix == ".md" and (ROOT / path).is_file():
        return (ROOT / path).resolve()
    if path.is_file():
        return path.resolve()
    stem = path.name.removesuffix(".md")
    matches = [p for p in all_recipes() if p.stem == stem]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        fail(f"no recipe called '{name}'. Recipes: {', '.join(p.stem for p in all_recipes())}")
    fail(f"'{name}' matches several recipes; give the path instead: {', '.join(map(str, matches))}")


# -- reading the recipe source ------------------------------------------------

def directive_body(source, name):
    match = re.search(r"^(`{3,})\{" + name + r"\}[^\n]*\n(.*?)^\1\s*$", source, re.S | re.M)
    return match.group(2) if match else ""


def recipe_metadata(md_path):
    source = md_path.read_text(encoding="utf-8")
    authors = []
    for line in directive_body(source, "authors_fairplus").splitlines():
        if ":" not in line:
            continue
        key, roles = (part.strip() for part in line.split(":", 1))
        info = CONTROLLED_AUTHOR_LIST.get(key)
        if info is None:
            fail(f"{md_path.name}: author '{key}' is not in CONTROLLED_AUTHOR_LIST")
        authors.append({**info, "roles": roles})

    options = dict(re.findall(r"^:(\w+):\s*(.*?)\s*$", directive_body(source, "panels_fairplus"), re.M))
    options = {k: v.strip("'\"") for k, v in options.items()}
    license_id = directive_body(source, "license_fairplus").strip() or "CC-BY-4.0"
    return {"authors": authors, "options": options, "license": license_id}


def git_commit():
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, check=True)
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", "content", "_ext"],
                               capture_output=True, text=True, check=True).stdout.strip()
        return out.stdout.strip() + ("+changes" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return None


# -- building the print HTML --------------------------------------------------

def title_block(meta, args, page_url):
    e = html.escape
    rows = []
    people = []
    for a in meta["authors"]:
        orcid = (f' <a class="fy-orcid" href="https://orcid.org/{e(a["orcid"])}">'
                 f'ORCID {e(a["orcid"])}</a>') if a["orcid"] else ""
        people.append(f'<li><strong>{e(a["name"])}</strong>, {e(a["affiliation"])}{orcid}'
                      f'<br><span class="fy-roles">{e(a["roles"])}</span></li>')
    rows.append(("Authors", f'<ul class="fy-authors">{"".join(people)}</ul>'))

    if args.doi:
        doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", args.doi.strip())
        rows.append(("DOI", f'<a href="https://doi.org/{e(doi)}">https://doi.org/{e(doi)}</a>'))
    options = meta["options"]
    if options.get("identifier_link", "").startswith("https://w3id.org/faircookbook/"):
        rows.append(("Originally in", f'The FAIR Cookbook as <a href="{e(options["identifier_link"])}">'
                                      f'{e(options.get("identifier_text", ""))}</a>'))
    elif options.get("identifier_link") and not args.doi:
        rows.append(("Identifier", f'<a href="{e(options["identifier_link"])}">'
                                   f'{e(options.get("identifier_text", ""))}</a>'))

    label, url = LICENSES.get(meta["license"], (meta["license"], ""))
    rows.append(("Licence", f'<a href="{url}">{e(label)}</a>' if url else e(label)))

    version = args.version or args.date
    commit = git_commit()
    rows.append(("Version", e(version) + (f' <span class="fy-muted">(source commit {e(commit)})</span>'
                                          if commit else "")))
    rows.append(("Date", e(args.date)))
    if page_url:
        rows.append(("Online", f'<a href="{e(page_url)}">{e(page_url)}</a>'))

    table = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    return f'<table class="fy-print-meta">{table}</table>'


def make_print_html(html_path, md_path, meta, args):
    soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "lxml")
    article = soup.select_one("article.bd-article")
    if article is None:
        fail(f"{html_path} has no <article class='bd-article'>; was it built with sphinx-book-theme?")

    rel_page = html_path.relative_to(args.html_dir).as_posix()
    page_url = args.base_url + rel_page if args.base_url else ""

    # strip website-only parts
    for el in article.select("span.section-number, a.headerlink, .prev-next-footer, .sd-tab-set > input"):
        el.decompose()
    for details in article.find_all("details"):
        details["open"] = ""
    # tabs: show every tab, each with its label as a small heading
    for label in article.select(".sd-tab-set > label.sd-tab-label"):
        label.name = "p"
        label["class"] = ["fy-print-tab-label"]
    # the RDMkit / FAIRsharing / FAIRtoolkit cards: stack them for print
    for grid in article.select(".sd-container-fluid"):
        grid["class"] = grid.get("class", []) + ["fy-print-grid"]

    # links: make relative links absolute, or drop them when the site URL is unknown
    page_dir = html_path.parent
    for a in article.find_all("a", href=True):
        href = a["href"]
        if re.match(r"^(#|[a-z][a-z0-9+.-]*:)", href, re.I):
            continue
        if args.base_url:
            target = (page_dir / href.split("#")[0]).resolve()
            fragment = "#" + href.split("#", 1)[1] if "#" in href else ""
            try:
                a["href"] = args.base_url + target.relative_to(args.html_dir.resolve()).as_posix() + fragment
            except ValueError:
                a.unwrap()
        else:
            a.unwrap()

    # resources (images, CSS, scripts) by absolute file:// URI
    def file_uri(ref):
        return (page_dir / ref.split("?")[0]).resolve().as_uri()

    for img in article.find_all("img", src=True):
        if not re.match(r"^[a-z][a-z0-9+.-]*:", img["src"], re.I):
            img["src"] = file_uri(img["src"])

    styles = [file_uri(link["href"]) for link in soup.head.find_all("link", rel="stylesheet")]
    styles.append(PRINT_CSS.resolve().as_uri())
    scripts = [file_uri(s["src"]) for s in soup.find_all("script", src=True)
               if any(name in s["src"] for name in KEEP_SCRIPTS)]

    h1 = article.find("h1")
    title = h1.get_text(" ", strip=True) if h1 else md_path.stem
    logo = (args.html_dir / "_static/images/logo/tdcc-lsh-logo.png").resolve().as_uri()
    header = (f'<header class="fy-print-header"><img src="{logo}" alt="TDCC-LSH logo">'
              f'<div><div class="fy-print-site">FAIRify Recipes</div>'
              f'<div class="fy-muted">a TDCC-LSH project</div></div></header>')
    if h1:
        h1.insert_before(BeautifulSoup(header, "lxml").header)
        h1.insert_after(BeautifulSoup(title_block(meta, args, page_url), "lxml").table)

    author_names = ", ".join(a["name"] for a in meta["authors"])
    running = html.escape(title.replace('"', "'"))
    head = "\n".join(
        ['<meta charset="utf-8">',
         f"<title>{html.escape(title)}</title>",
         f'<meta name="author" content="{html.escape(author_names)}">',
         *[f'<link rel="stylesheet" href="{s}">' for s in styles],
         f'<style>@page {{ @bottom-left {{ content: "{running}"; }} }}</style>',
         *[f'<script src="{s}"></script>' for s in scripts]])
    return (f'<!DOCTYPE html>\n<html lang="en" data-theme="light" data-mode="light">\n<head>\n{head}\n</head>\n'
            f'<body class="fy-print">\n<main class="bd-main"><div class="bd-content">'
            f'<div class="bd-article-container">{article}</div></div></main>\n</body>\n</html>\n')


# -- printing -----------------------------------------------------------------

def find_browser(explicit):
    for name in ([explicit] if explicit else []) + BROWSERS:
        path = shutil.which(name) if name else None
        if path:
            return path
    fail("Chromium was not found; install the Debian package 'chromium', or set CHROMIUM=/path/to/browser")


def print_pdf(browser, html_file, pdf_file):
    with tempfile.TemporaryDirectory(prefix="fairify-pdf-") as profile:
        base = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
                f"--user-data-dir={profile}", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                "--allow-file-access-from-files", f"--print-to-pdf={pdf_file}", html_file.as_uri()]
        result = subprocess.run(base, capture_output=True, text=True, timeout=180)
        if (result.returncode != 0 or not pdf_file.exists()) and os.geteuid() == 0:
            # Chromium refuses to run its sandbox as root (e.g. in containers)
            result = subprocess.run(base[:1] + ["--no-sandbox"] + base[1:],
                                    capture_output=True, text=True, timeout=180)
        if result.returncode != 0 or not pdf_file.exists():
            fail(f"Chromium could not print {html_file.name}:\n{result.stderr.strip()[-2000:]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("recipes", nargs="*", help="recipe .md paths or file names (default: all recipes)")
    parser.add_argument("--html-dir", type=Path, default=ROOT / "_build" / "html",
                        help="the HTML build (default: _build/html)")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "_build" / "pdf",
                        help="where to write the PDFs (default: _build/pdf)")
    parser.add_argument("--doi", default=os.environ.get("DOI", ""),
                        help="DOI to print on the title page, e.g. one reserved in Zenodo")
    parser.add_argument("--version", default=os.environ.get("VERSION", ""),
                        help="version to print (default: the date)")
    parser.add_argument("--date", default=datetime.date.today().isoformat(),
                        help="date to print (default: today)")
    parser.add_argument("--base-url", default=os.environ.get("FAIRIFY_BASEURL", ""),
                        help="public URL of the site, used for links and the 'Online' line")
    parser.add_argument("--keep-html", action="store_true", help="keep the intermediate print HTML")
    args = parser.parse_args()

    if args.base_url and not args.base_url.endswith("/"):
        args.base_url += "/"
    args.html_dir = args.html_dir.resolve()
    args.out_dir = args.out_dir.resolve()
    if not (args.html_dir / "index.html").is_file():
        fail(f"no HTML build in {args.html_dir}; run 'make html' first")

    recipes = [resolve_recipe(r) for r in args.recipes] if args.recipes else all_recipes()
    if args.doi and len(recipes) != 1:
        fail("--doi/DOI can only be used for a single recipe")

    browser = find_browser(os.environ.get("CHROMIUM"))
    args.out_dir.mkdir(parents=True, exist_ok=True)

    # first write all print pages, so that problems show up before printing
    jobs = []
    for md_path in recipes:
        rel = md_path.relative_to(ROOT).with_suffix(".html")
        html_path = args.html_dir / rel
        if not html_path.is_file():
            fail(f"{html_path} does not exist; is {md_path.name} in a toctree, and is the build current?")
        meta = recipe_metadata(md_path)
        html_file = args.out_dir / f"{md_path.stem}.print.html"
        pdf_file = args.out_dir / f"{md_path.stem}.pdf"
        html_file.write_text(make_print_html(html_path, md_path, meta, args), encoding="utf-8")
        pdf_file.unlink(missing_ok=True)
        jobs.append((html_file, pdf_file))

    # printing mostly waits for Chromium and remote images: run several at once
    def run(job):
        html_file, pdf_file = job
        print_pdf(browser, html_file, pdf_file)
        if not args.keep_html:
            html_file.unlink()
        return pdf_file

    with ThreadPoolExecutor(max_workers=min(4, len(jobs)) or 1) as pool:
        for pdf_file in pool.map(run, jobs):
            shown = pdf_file.relative_to(ROOT) if pdf_file.is_relative_to(ROOT) else pdf_file
            print(f"wrote {shown} ({pdf_file.stat().st_size // 1024} kB)")


if __name__ == "__main__":
    main()
