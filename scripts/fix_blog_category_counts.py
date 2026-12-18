#!/usr/bin/env python3
"""Correct the category counts in the /blog/ sidebar after quarto render.

Quarto counts categories over *every* listing on a page, so on /blog/ a
highlighted post is counted once in the archive and again in its highlight
listing (the "All" total is inflated the same way). This rewrites the counts
using only the archive listing (`all-posts`), which holds each post exactly once.

It works on the static HTML (every archive row is in the page; pagination only
happens in the browser), so readers get correct numbers without any JS.
"""

import argparse
import base64
import os
import re
import sys
import urllib.parse
from html.parser import HTMLParser

PAGE = "blog/index.html"
LISTING_ID = "listing-all-posts"

# Sidebar entries look like (the "All" entry has data-category=""):
#   <div class="category" data-category="BASE64">name <span class="quarto-category-count">(12)</span></div>
SIDEBAR_COUNT = re.compile(
    r'(<div class="category[^"]*" data-category="(?P<cat>[^"]*)">'
    r'[^<]*<span class="quarto-category-count">\()(?P<n>\d+)(\))'
)

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
             "link", "meta", "source", "track", "wbr"}


def decode(b64):
    """Quarto stores categories as base64(encodeURIComponent(text))."""
    return urllib.parse.unquote(base64.b64decode(b64).decode())


class ArchiveItems(HTMLParser):
    """Collect each item's categories from inside the archive listing."""

    def __init__(self):
        super().__init__()
        self.depth = 0  # >0 while inside the archive listing element
        self.items = []  # one list of categories per post

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if self.depth == 0:
            if attrs.get("id") == LISTING_ID:
                self.depth = 1
            return
        if tag not in VOID_TAGS:
            self.depth += 1
        if "data-index" in attrs:  # one element per listing item
            cats = attrs.get("data-categories")
            self.items.append(decode(cats).split(",") if cats else [])

    def handle_endtag(self, tag):
        if self.depth > 0 and tag not in VOID_TAGS:
            self.depth -= 1


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "src/_site"),
        help="Quarto output directory (default: $QUARTO_PROJECT_OUTPUT_DIR or src/_site)",
    )
    args = parser.parse_args()
    path = os.path.join(args.output_dir, PAGE)
    if not os.path.exists(path):
        print(f"Warning: /{PAGE} not found, skipping category counts")
        return

    with open(path, encoding="utf-8") as f:
        html = f.read()
    archive = ArchiveItems()
    archive.feed(html)
    if not archive.items:
        # Most likely Quarto changed its markup: leave the page as rendered.
        print(f"Warning: no #{LISTING_ID} items in /{PAGE}, counts left as rendered",
              file=sys.stderr)
        return

    counts = {}
    for cats in archive.items:
        for cat in cats:
            counts[cat] = counts.get(cat, 0) + 1

    def fix(m):
        cat = decode(m["cat"]) if m["cat"] else None  # None = the "All" entry
        n = len(archive.items) if cat is None else counts.get(cat, 0)
        return f"{m[1]}{n}{m[4]}"

    html, replaced = SIDEBAR_COUNT.subn(fix, html)
    if replaced == 0:
        print(f"Warning: no category counts found in /{PAGE}", file=sys.stderr)
        return
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Fixed {replaced} category counts on /{PAGE} "
          f"({len(archive.items)} posts in #{LISTING_ID})")


if __name__ == "__main__":
    main()
