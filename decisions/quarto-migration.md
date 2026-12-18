# Quarto migration

(NOTE: AI-generated)

## Background

The site was originally built with [Nikola](https://getnikola.com/), a Python-based
static site generator. After several years, the toolchain had accumulated friction:
Python environment management for Nikola itself, Mako templates for any customization,
and a confusing two-branch deploy model (`src` branch = source, `master` branch =
rendered HTML committed directly). This document records the key design decisions made
during the migration to Quarto.

---

## Why Quarto

Quarto was chosen over other options (Hugo, Jekyll, Astro, plain Pandoc) because:

- Native Jupyter notebook rendering — blog posts are mixed `.qmd` and `.ipynb`; Quarto
  handles both first-class with no plugins
- KaTeX math support built-in, globally enabled with one config line
- RSS feed generation for listing pages with no extra plugin
- Category/tag listing pages with filter sidebar out of the box
- The Quarto CLI has a single `quarto render` / `quarto preview` workflow with no Python
  environment to manage separately

---

## Repository layout: `src/` subdirectory

**Decision:** The Quarto project root is `src/`, not the repo root.

**Why:** The repo contains files that are not part of the website
(`decisions/`, `scripts/`, `README.md`, `CLAUDE.md`, `DEVELOPMENT.md`). Putting the
Quarto project at the repo root would require either excluding all those paths from
the render or polluting `_quarto.yml` with an exclusion list. A `src/` subdirectory
keeps website source cleanly separate and lets repo-level docs live at the top level
without any configuration workarounds.

**Build commands use:** `quarto render src/` or `quarto preview src/`.

---

## URL preservation: directory-per-page

**Decision:** Every page is `src/path/to/slug/index.qmd`, not `src/path/to/slug.qmd`.

**Why:** Quarto renders `foo.qmd` → `foo.html`. GitHub Pages serves `/foo` and
`/foo.html` but *not* `/foo/` (with trailing slash). All existing URLs on the Nikola
site used trailing slashes (Nikola's `PRETTY_URLS = True`). To avoid breaking those
URLs the directory form is required: `foo/index.qmd` → `foo/index.html` → URL `/foo/`
works correctly.

---

## Old year-directory posts: keep the nested path

**Decision:** Posts from 2018–2020 that were stored as
`posts/YYYY/MM/DD/slug.md` in Nikola are placed at
`src/blog/YYYY/MM/DD/slug/index.qmd`, preserving the full path.

**Why:** Nikola used the `YYYY/MM/DD/slug` path as the URL for those posts (not
a date-prefixed flat slug). Changing the URL would break links from external sites.
The initial migration incorrectly placed these at `src/blog/slug/index.qmd`
(flat, no date); this was corrected in a follow-up commit once the mismatch was noticed.

---

## `tags:` → `categories:` frontmatter rename

**Decision:** Nikola's `tags:` frontmatter key is renamed to `categories:` in Quarto.

**Why:** Quarto's listing and category-filter features use `categories` as the
canonical frontmatter key. Quarto does not understand `tags` at all — keeping the
old key would silently drop all post tags from the listing filter.

---

## KaTeX enabled globally, no per-post flag

**Decision:** `html-math-method: katex` is set in `_quarto.yml` for all pages.
Posts do not carry a `has_math:` field.

**Why:** Nikola required `has_math: true` on each post to inject the math library.
Quarto's global config removes that per-post overhead. KaTeX loads efficiently
enough that enabling it everywhere has negligible cost. The per-post flag was a
Nikola implementation detail, not a meaningful content signal.

The switch from MathJax to KaTeX was already made in the Nikola version of the site
(see `decisions/math-rendering.md`), so the renderer is unchanged.

---

## `description:` field removed from posts

**Decision:** The initial migration added auto-extracted `description:` fields to
every post; these were subsequently bulk-removed.

**Why:** The auto-extraction (taking text before `<!-- TEASER_END -->`) produced
awkward, truncated descriptions that didn't add value in listings. Quarto's listing
`type: default` shows the beginning of the post body as a teaser when no
`description` is present, which is a better default. New posts written directly in
Quarto can opt in to an explicit `description:` when the auto-teaser is inadequate,
but it is not required.

---

## Blog structure: one page with highlights + full archive

**Decision:** `/blog/` is a single page: curated highlight listings (see
"Curation via a `highlight:` frontmatter field" below) followed by a compact
table of every post with a category sidebar. It replaced an earlier split into
a curated `/blog/` and a separate `/blog/all/` archive, which now redirects to
`/blog/` (keeping any `#category=...` filter).

**Why:** Two pages for one blog was awkward. A table with one row per post keeps
the full archive scannable, so it doesn't swamp the highlights above it.

**Quarto quirks on this page** (handled in `src/assets/js/blog-index.js` and
`scripts/fix_blog_category_counts.py`):

- The category sidebar filters *every* listing on the page, so while a category
  is selected the highlight sections show only matching highlighted posts (or
  "No matching items"). Accepted, to keep things simple.
- Sidebar counts (and the "All" total) add up across listings, so highlighted
  posts would be counted twice, and Quarto has no option to count only one
  listing. A post-render script recounts them from the archive table in the
  static HTML, so no JS is needed. If Quarto's markup changes, it warns and
  leaves Quarto's counts in place.
- Quarto re-applies `#category=...` when the hash changes (so the same-page
  Top topics links work), but leaves the filter on when the hash is removed,
  e.g. Back to plain `/blog/`. A small `hashchange` listener clears it.

---

## RSS feed at `/rss.xml`

**Decision:** The canonical RSS feed URL remains `/rss.xml` even though Quarto
generates it next to the listing page, at `/blog/index.xml`.

**Why:** Feed readers and existing subscribers expect `/rss.xml`. Quarto has no
built-in mechanism to rename a generated feed file, GitHub Pages can't do
server-side redirects, and feed readers don't follow HTML meta-refresh redirects.
The `scripts/generate_redirects.py` post-render script copies
`_site/blog/index.xml` → `_site/rss.xml`. It copies rather than moves because
`/blog/` advertises its feed at `index.xml` (`<link rel="alternate">`).

---

## Curation via a `highlight:` frontmatter field (not categories)

**Decision:** Posts are curated onto the `/blog/` landing page with a custom
frontmatter field `highlight: months | years | all-time` (the intended highlight
horizon), not with `_`-prefixed categories. Which values appear in which listing,
and any caps, are configured in `src/blog/index.qmd`, which is the source of truth.
In short: the short-horizon tier is capped so it rolls off on its own; the
longer-horizon tiers are shown together and uncapped.

**Why:** The original migration kept the Nikola meta-tags (`_recent-highlight`,
`_all-time-best`, `_all-time-highlight`) as regular categories because Quarto has
no hidden tags. That had two problems: the markers showed up in the public
category sidebar, and the recent marker went stale unless it was removed by hand.
A custom metadata field is invisible to the category machinery, and capping the
short-horizon listing makes old highlights expire on their own.

**Trade-offs / alternatives considered:**

- The cap is count-based, not time-based: after a long quiet period an old post
  can still sit under the recent listing. A `highlight-until:` date would fix
  that but needs a pre-render script, since Quarto listings cannot compare a field
  to today's date. Revisit if this becomes annoying.
- A cap applies to a whole listing and drops the *oldest* posts first, so tiers for
  old posts (e.g. `all-time`) should not share a capped listing.
- A numeric quality rating was considered; Quarto can sort on a field but cannot
  combine or threshold fields, so it does not help here.
- Other designs considered: an ordered path list in `blog/index.qmd` for the
  permanent tier; a `stars:` rating mapped to expiry windows by a pre-render
  script; a single flat "featured" list; per-post `highlight-until:` dates.

---

## Redirects via post-build script

**Decision:** Legacy URL redirects (`/links/` → `/resources/`, `/about/` → `/`,
`/blog/all/` → `/blog/`) are generated by `scripts/generate_redirects.py`, which
runs after `quarto render`.

**Why:** Quarto has no built-in redirect mechanism. The script writes standard
HTML meta-refresh files into the output directory (`_site/links/index.html`,
etc.), plus a one-line script that carries the URL hash over (old
`/blog/all/#category=...` links). It is hooked as `post-render` in `_quarto.yml`
so it runs automatically during `quarto render`.

---

## `execute: freeze: true` for notebooks

**Decision:** All notebooks use frozen execution (`execute: freeze: true` in
`_quarto.yml`).

**Why:** Re-executing notebooks on every `quarto render` would require all
notebook dependencies (PyTorch, JAX, etc.) to be present in the build environment
and would make renders slow. The source notebooks already contain pre-computed
outputs. Freezing preserves those outputs without re-running the cells.

---

## `src/_freeze/site_libs/` is not committed

**Decision:** The rest of `src/_freeze/` is committed, but its `site_libs/`
subfolder is gitignored.

**Why:** After a full render Quarto copies the project's `site_libs` into
`_freeze/site_libs`, minus the libraries it knows it can regenerate. Whenever it
restores a frozen post it copies that folder back over the freshly generated
libraries. The folder ends up holding Quarto's own listing and clipboard scripts,
and a committed copy keeps serving whichever Quarto version first wrote it, even
after upgrades (locally and on CI). Nothing errors and git shows no change. This
was found because the deployed `quarto-listing.js` was older than the installed
Quarto's.

The folder exists for libraries that only a post's *executed* output brings
(e.g. htmlwidgets), which a restored post can't recreate. No current post needs
it: the frozen results declare no such dependencies, and the one post with
interactive output loads its JS from a CDN via tags stored in its own results.

**Trade-offs:**

- If a future post's output needs its own JS libraries, CI won't have them
  (they would only exist in the untracked folder). Then either commit that post's
  libraries or go back to committing the folder and refreshing it after Quarto
  upgrades.
- A local copy of the folder still goes stale after upgrading Quarto locally,
  which only affects local renders. Delete it to refresh.

---

## Footer: social links, no dynamic build date

**Decision:** The page footer contains social links and a static copyright line.
No dynamic "last built on" date is included.

**Why:** Quarto does not process shortcodes in `_quarto.yml` footer values.
Adding a dynamic build date would require either a pre-render script that writes
a `_variables.yml` file and a custom HTML partial, or a post-render find-and-replace
step. For a personal blog this complexity is not worth the benefit — the site
version is visible in the git history if needed.
