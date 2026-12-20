"""The GitHub Pages site in docs/ must stay complete and interlinked."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

PAGES = [
    "index.html",
    "vision-lab.html",
    "power-bi.html",
    "football.html",
    "titanic.html",
    "shop.html",
    "restaurant.html",
    "real-estate.html",
]


@pytest.mark.parametrize("page", PAGES)
def test_docs_page_exists_with_title_and_nav(page):
    path = DOCS / page
    assert path.is_file(), f"docs/{page} is missing"
    html = path.read_text(encoding="utf-8", errors="replace")

    assert html.lstrip().lower().startswith("<!doctype html"), (
        f"docs/{page} does not start with a doctype"
    )
    assert "</html>" in html.lower(), f"docs/{page} looks truncated"

    title = re.search(r"<title>([^<]+)</title>", html, flags=re.IGNORECASE)
    assert title and title.group(1).strip(), f"docs/{page} has no <title>"

    # Navigation: links to sibling pages, and every such link must resolve.
    hrefs = re.findall(r'href="([^"#]+\.html)(?:#[^"]*)?"', html)
    internal = [h for h in hrefs if not h.startswith(("http://", "https://", "//"))]
    assert internal, f"docs/{page} has no nav links to sibling pages"
    for href in internal:
        assert (DOCS / href).is_file(), f"docs/{page} links to missing {href}"


def test_docs_nojekyll_present():
    # Keeps GitHub Pages serving the static files as-is.
    assert (DOCS / ".nojekyll").is_file()
