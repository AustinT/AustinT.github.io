# Development

Notes on how to work on this website.

## Repository layout

```
src/          # Quarto project root (website source)
scripts/      # Build utilities
decisions/    # Design decision records
publications/ # Git submodule: AustinT/austin-tripp-publications (.bib files)
book-summaries/ # Git submodule: AustinT/book-summaries (book summary entries)
```

## Checklist for updating the website

1. Edit files in `src/` (usually `.qmd` files).
2. Check that pages render correctly locally: `quarto preview src/`
3. Commit changes on a separate branch, then merge to `src`.
4. Deploy (see below).

## Leftover TODOs

Pushing to `src` deploys the site, so the publish workflow
(`.github/workflows/publish.yml`) first searches the source for `TODO` and fails
without deploying if it finds one. If a mention is intentional, add
`<!-- todo-ok -->` to the same line. Newly generated paper pages contain TODO
placeholders, so write or delete each of those sections before pushing.

## Adding paper pages

Paper pages live in `src/research/papers/` and are scaffolded from the `publications/` submodule
(`github.com/AustinT/austin-tripp-publications`), which contains multiple `.bib` files.

After cloning the repo, initialise the submodule:

```bash
git submodule update --init
```

To generate pages for new `.bib` entries (existing pages are never overwritten):

```bash
python3 scripts/generate_paper_pages.py
```

Each BibTeX entry must have two custom fields or the script will complain:

- `website_exclude = {true|false}` — if absent, the script warns loudly and skips the entry.
  Set to `false` to generate a page; `true` to skip.
- `website_slug = {my-slug}` — required when `website_exclude = false`. Determines the page
  URL (`/research/papers/my-slug/`).

An optional third field controls an extra button on the paper page:

- `authoritative_link = {https://...}` — when present alongside the standard URL/DOI, the page
  shows two buttons: "Authoritative version" and "Official version".

If a `.bib` field contains a LaTeX accent not in the script's lookup table, the script raises
an error identifying the entry and field. Convert it to Unicode in the `.bib` file and re-run.

## Book summaries

Book summaries live in their own repo, `github.com/AustinT/book-summaries`, included
here as the `book-summaries/` submodule. See that repo's README for the entry format
(one Markdown file per book in `books/`, with YAML frontmatter).

On every `quarto render` / `quarto preview` / `quarto publish`, the pre-render script
`scripts/copy_book_summaries.py` copies the entries into `src/books/`. These copies are
gitignored: never edit them there, edit them in the `book-summaries` repo. The tracked
files in `src/books/` are the listing page (`index.qmd`) and `_metadata.yml`.
`src/filters/date-finished.lua` makes the pages show the entry's `date_finished`.

Initialise the submodule after cloning (the same command as for paper pages above):

```bash
git submodule update --init
```

To add or edit a summary:

1. Commit and push the change in the `book-summaries` repo.
2. In this repo, pull the new version and commit the updated submodule pointer:

   ```bash
   git submodule update --remote book-summaries
   git add book-summaries
   git commit -m "Update book summaries"
   ```

3. Deploy as usual.

The copy happens once when a render or preview starts, so after editing a summary
while previewing, re-run `python3 scripts/copy_book_summaries.py` (or restart the
preview). To preview a local clone instead of the submodule, set `BOOK_SUMMARIES_DIR` to
its path. Why entries are copied rather than mounted: see `decisions/book-summaries.md`.

## Python environment

A top-level uv environment provides numpy, scipy, matplotlib, pandas, and Jupyter for use in blog posts with executable Python cells.

```bash
uv sync          # create/update .venv
uv run quarto preview src/   # preview with the venv active
```

The kernel is registered as `website-blog`. Add `jupyter: website-blog` to a post's frontmatter to execute Python cells. For posts needing different packages, create a per-post uv env and register a separate kernel (see [Per-post Python environments](#per-post-python-environments)).

## How to build/serve locally

```bash
uv run quarto preview src/
```

## How to render (without serving)

```bash
quarto render src/
```

## How to deploy

```bash
quarto publish gh-pages src/ --no-browser
```

This renders the site, runs the post-render scripts automatically, and pushes
to the `gh-pages` branch. Alternatively, push to the `src` branch to trigger the
GitHub Actions workflow automatically.

To skip CI on a push (e.g. for a README-only change): include `[skip ci]` in the
commit message.

## Adding blog posts

Create `src/blog/YYYY-MM-DD-slug/index.qmd` with frontmatter:

```yaml
---
title: "Post title"
date: YYYY-MM-DD
categories:
    - tag1
    - tag2
description: "One-sentence summary shown in listings."
---
```

Use KaTeX math anywhere — it's enabled globally.

### Highlighting a post on the blog front page

Add an optional `highlight:` field to the frontmatter (it is a regular metadata
field, not a category, so it never appears in the public tag list):

```yaml
highlight: months        # or: years, all-time
```

The value is how long you expect the post to stay highlighted. To keep a post visible
longer, promote it by editing the value (`months` → `years` → `all-time`).

For (legacy) Jupyter-notebook posts, put the field in the YAML of the raw frontmatter cell.

The site homepage (`src/index.qmd`) also shows the newest few highlighted posts,
whatever their value.

### Citations and Google Scholar

Both are opt-in per post (the default is set in `src/blog/_metadata.yml`):

- **Neither (default)**: personal posts, news, announcements, short takes, link posts.
- **`citation: true`**: substantive posts which somebody might want to reference.
  Adds a "Citation" section (with BibTeX) to the end of the post.
- **`citation: true` and `google-scholar: true`**: technical work which reads like a
  short paper or technical report. Also adds the metadata tags which Google Scholar
  looks for. Opinion posts should not use this: Scholar's
  [guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html) exclude editorials.

## Plain-text copies

`llms-txt: true` in `src/_quarto.yml` makes Quarto write a Markdown copy of every page
next to it (`index.llms.md`), plus an index of them at `/llms.txt`. The copies are made
from the rendered HTML, so embedded content such as iframes is left out.

`src/filters/plain-text.lua` adds the "Plain text version" button below the badges on blog
posts.

In the copies, the badges are a list with their tooltip notes written out
(`src/filters/badges.lua`). This relies on class names internal to Quarto, so check a
copy after upgrading.

To leave something out of the copies, give it `::: {.content-hidden when-format="llms-txt"}`.

### Expected build warning

Each blog post logs this during a render:

```
WARN: Unable to resolve link target: blog/<post>/index.llms.md
```

It is harmless. Quarto checks the button's link while rendering the page, before it has
written the Markdown copy. We leave the warning visible rather than suppress it.

## Redirects

Legacy URLs `/links/`, `/about/` and `/blog/all/` are handled by
`scripts/generate_redirects.py`, which writes redirect HTML into the render output
directory after `quarto render`. The same script copies the blog feed
(`/blog/index.xml`) to the legacy feed URL `/rss.xml`.

## Per-post Python environments

For a post with unique package requirements:

```bash
cd src/blog/YYYY-MM-DD-slug/
uv init --no-package
uv add some-special-package ipykernel
uv run python -m ipykernel install --user --name my-post-kernel
```

Then in the post's frontmatter: `jupyter: my-post-kernel`.

Note: kernel registrations live at `~/.local/share/jupyter/kernels/` and must be re-registered on a new machine.

## My thoughts on some design choices

See `./decisions` for design issues that I've thought through and explanations
of why I made these decisions.
