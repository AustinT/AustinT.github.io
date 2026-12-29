# Website

This is source code for my personal website. It is a static site built with
Quarto, mostly using Quarto Markdown (`.qmd`) as the source.

## Site structure

- `src/` — Quarto project root (all website source lives here)
  - `src/_quarto.yml` — Quarto configuration (site title, URL, navbar, theme, etc.)
  - `src/index.qmd` — Home page
  - `src/blog/` — Blog posts (one subdirectory per post: `YYYY-MM-DD-slug/index.qmd`)
  - `src/blog/index.qmd` — Blog listing page
  - `src/blog-images/` — Static images served at `/blog-images/`
  - `src/books/` — Book summaries. `index.qmd` (listing page) and `_metadata.yml` are tracked; the entry `.md` files are **copied in at build time, gitignored, do not edit** (see DEVELOPMENT.md)
  - `src/assets/` — Other static assets served at `/assets/`
  - `src/CNAME` — GitHub Pages custom domain file
  - `src/_site/` — **generated output, do not edit directly** (gitignored)
- `scripts/` — Build utilities
  - `scripts/generate_redirects.py` — Post-build: writes legacy redirect HTML files
  - `scripts/fix_blog_category_counts.py` — Post-build: corrects category counts on `/blog/`
  - `scripts/copy_book_summaries.py` — Pre-build: copies entries from the `book-summaries/` submodule into `src/books/`
- `book-summaries/` — Git submodule: AustinT/book-summaries (the source of truth for book summaries; edit there)

## Post frontmatter format

Blog posts use YAML frontmatter like:

```yaml
---
title: "Post title"
date: YYYY-MM-DD
categories:
    - tag1
    - tag2
---
```

`highlight: months | years | all-time` is optional and puts the post on
the `/blog/` front page (see DEVELOPMENT.md). It is not a category.

`description:` is optional. If omitted, Quarto shows the start of the post body as a teaser in listings.

KaTeX math is enabled globally — no `has_math` field needed.

## Workflow

- Edit `.qmd` files in `src/`
- Preview locally: `quarto preview src/`
- Deploy: `quarto publish gh-pages src/ --no-browser` (renders + runs redirect script automatically)

## Documentation

Any changes to the way the website code is run or managed should be reflected
in README.md or DEVELOPMENT.md
