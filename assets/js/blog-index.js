// Blog landing page (src/blog/index.qmd).
//
// Quarto's listing script applies #category=... on page load and on hash
// changes, but does nothing when the hash is removed (e.g. Back to plain
// /blog/), leaving the old category filter on. Clear it in that case.
window.addEventListener("hashchange", function () {
  if (location.hash === "" && typeof activateCategory === "function") {
    activateCategory(""); // from quarto-listing.js
  }
});
