/* Sidebar progress marks: a green check for completed games, a
 * dot for started ones. Read-only over each game's saved
 * progress; corrupt or missing entries simply get no mark. */
(function () {
  "use strict";
  document.querySelectorAll(".sidebar-menu a[data-storage-key]").forEach(
    function (link) {
      var raw;
      try { raw = localStorage.getItem(link.getAttribute("data-storage-key")); }
      catch (e) { return; }
      if (!raw) return;
      var done = 0;
      try {
        var checked = (JSON.parse(raw) || {}).checked || {};
        done = Object.keys(checked).filter(function (k) {
          return checked[k];
        }).length;
      } catch (e) { return; }
      if (!done) return;
      var total = parseInt(link.getAttribute("data-count"), 10) || 0;
      var mark = document.createElement("span");
      if (total && done >= total) {
        mark.className = "sidebar-mark sidebar-mark-done";
        mark.innerHTML = '<i class="bi bi-check-circle-fill" aria-hidden="true"></i>';
        mark.setAttribute("aria-label", "Completed");
      } else {
        mark.className = "sidebar-mark sidebar-mark-started";
        mark.setAttribute("aria-label", "In progress");
      }
      link.appendChild(mark);
    }
  );
})();
