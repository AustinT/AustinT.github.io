#!/usr/bin/env python3
"""Copy book summaries from the book-summaries submodule into src/books/.

Runs before `quarto render` / `quarto preview` (see `pre-render` in
src/_quarto.yml). The copies are gitignored; src/books/index.qmd (the listing
page) is the only tracked file there. Copying (rather than mounting the
submodule at src/books/) gives clean URLs: /books/<entry>.html.

Files whose content is unchanged are left untouched. Rewriting them would bump
their modification times, and Quarto would then re-render every book page on
each `quarto preview` startup.
"""

import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
# BOOK_SUMMARIES_DIR overrides the submodule location (e.g. a local clone).
SOURCE_REPO = Path(os.environ.get("BOOK_SUMMARIES_DIR", REPO_ROOT / "book-summaries"))
SOURCE = SOURCE_REPO / "books"
DEST = REPO_ROOT / "src" / "books"


def main():
    if not SOURCE.is_dir():
        sys.exit(
            f"Book summaries not found at {SOURCE}.\n"
            "Run: git submodule update --init book-summaries"
        )
    DEST.mkdir(exist_ok=True)
    entries = sorted(SOURCE.glob("*.md"))
    names = {entry.name for entry in entries}
    # Remove stale copies (e.g. entries deleted or renamed in the source repo).
    removed = 0
    for old in DEST.glob("*.md"):
        if old.name not in names:
            old.unlink()
            removed += 1
    updated = 0
    for entry in entries:
        dest = DEST / entry.name
        if dest.exists() and dest.read_bytes() == entry.read_bytes():
            continue
        shutil.copyfile(entry, dest)
        updated += 1
    print(
        f"Book summaries: {len(entries)} entries in {DEST.relative_to(REPO_ROOT)}/ "
        f"({updated} updated, {removed} removed)"
    )


if __name__ == "__main__":
    main()
