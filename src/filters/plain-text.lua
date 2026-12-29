-- Adds a "Plain text version" button to each blog post, pointing at the Markdown
-- copy that `llms-txt` writes next to the page. It goes below the badges, so
-- this filter must run after badges.lua.

-- Quarto leaves llms-hidden-content out of the Markdown copy (and unwraps it in
-- the HTML), and strips <nav> elements from the full-text RSS feed, where the
-- relative link would break. Hence one inside the other.
local BUTTON = [[
<nav class="plain-text-version"><div class="llms-hidden-content"><a class="btn btn-outline-secondary btn-sm" href="index.llms.md"><i class="bi bi-file-text"></i> Plain text version</a></div></nav>]]

function Pandoc(doc)
  -- Posts only: blog/<something>/index.*, not the blog listing page itself.
  if not quarto.doc.is_format("html") or not quarto.doc.input_file:match("/blog/.+/index%.%a+$") then
    return doc
  end

  local position = 1
  for i, block in ipairs(doc.blocks) do
    if block.t == "Div" and block.classes:includes("post-badges") then
      position = i + 1
      break
    end
  end

  table.insert(doc.blocks, position, pandoc.RawBlock("html", BUTTON))
  return doc
end
