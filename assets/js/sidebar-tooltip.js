/* Custom sidebar tooltip: full game title on hover/focus, since
   long titles truncate in the 250px sidebar. One floating
   element, positioned beside the hovered link; no native title
   attributes, so the style matches the site in both themes. */
(function () {
  "use strict";
  var tip = document.createElement("div");
  tip.className = "sidebar-tooltip";
  tip.setAttribute("role", "tooltip");
  tip.hidden = true;
  document.body.appendChild(tip);

  function show(link) {
    var text = link.getAttribute("data-tooltip");
    if (!text) return;
    tip.textContent = text;
    tip.hidden = false;
    var rect = link.getBoundingClientRect();
    var top = rect.top + rect.height / 2 - tip.offsetHeight / 2;
    top = Math.max(8, Math.min(top, window.innerHeight - tip.offsetHeight - 8));
    tip.style.top = top + "px";
    tip.style.left = (rect.right + 10) + "px";
  }
  function hide() { tip.hidden = true; }

  document.querySelectorAll(".app-sidebar [data-tooltip]").forEach(function (link) {
    link.addEventListener("mouseenter", function () { show(link); });
    link.addEventListener("mouseleave", hide);
    link.addEventListener("focus", function () { show(link); });
    link.addEventListener("blur", hide);
  });
  window.addEventListener("scroll", hide, true);
})();
