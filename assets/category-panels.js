// Preserve links to individual categories, including existing Talks bookmarks.
function revealCategory() {
  const panel = document.getElementById(location.hash.slice(1));
  if (panel?.matches('details.category-panel')) panel.open = true;
}
revealCategory();
window.addEventListener('hashchange', revealCategory);
