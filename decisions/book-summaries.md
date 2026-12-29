# Book summaries

NOTE: AI written file.

## Problem

My book summaries are Markdown files in a separate repo
(`github.com/AustinT/book-summaries`). I wanted them rendered on the website
too, with clean URLs (`/books/<entry>.html`), the repo kept separate, and no
Quarto-specific files in it.

## Constraints

- Quarto only renders files under `src/`.
- Output paths follow source paths, and the book repo keeps its entries in a
  `books/` folder. Mounting the repo at `src/books/` would give
  `/books/books/<entry>.html`, and the listing page could not live in the website
  repo (the mount point is the submodule's directory).

## Options considered

- **Mount the submodule inside `src/`.** No build step, but either the URLs have a
  redundant segment (mount elsewhere) or the listing page has to live in the book
  repo.
- **Move the entries to the book repo's root and mount at `src/books/`.** Clean URLs,
  but needs `index.qmd` in the book repo.
- **Symlink or `src/books.qmd` next to a mounted `src/books/`.** Fragile
  (Windows/CI for symlinks; GitHub Pages' file-vs-folder handling for the latter).
- **Copy at build time (adopted).** The submodule sits outside `src/`, and a
  pre-render script copies the entries into `src/books/`.

## Decision

Copy at build time: `scripts/copy_book_summaries.py`, hooked up as `pre-render` in
`src/_quarto.yml`. The copies are gitignored, so the website repo holds no duplicate
content, and all Quarto files (listing page, `_metadata.yml`, filter) live in the
website repo. The cost is a build step, and that a preview only copies once at
startup.

The script only rewrites entries whose content changed. Rewriting everything on each
run bumps every file's modification time, so `quarto preview` re-renders all the
book pages before it starts serving (roughly 15 seconds instead of a few).

The entries use a `date_finished` field (not `date`), so
`src/filters/date-finished.lua` copies it to `date` for the page title block. It
must come after `badges.lua` so book pages don't get the blog's age badges.
`src/books/_metadata.yml` relabels the title block "Published" as "Finished" for
book pages only.
