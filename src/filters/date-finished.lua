-- Book summaries use `date_finished` in their frontmatter (see the
-- book-summaries repo README). Copy it to `date` so the page title block shows
-- a date. Must come after badges.lua in _quarto.yml, so that the age badges
-- (derived from `date`) don't appear on book pages.
function Meta(meta)
  if meta.date_finished and not meta.date then
    meta.date = meta.date_finished
  end
  return meta
end
