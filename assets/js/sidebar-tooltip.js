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

  var shownAt = 0;
  function show(link) {
    shownAt = Date.now();
    var text = link.getAttribute("data-tooltip");
    if (!text) return;
    tip.textContent = text;
    tip.hidden = false;
    var rect = link.getBoundingClientRect();
    var top = rect.top + rect.height / 2 - tip.offsetHeight / 2;
    top = Math.max(8, Math.min(top, window.innerHeight - tip.offsetHeight - 8));
    if (link.getAttribute("data-tooltip-pos") === "below") {
      tip.style.top = (rect.bottom + 8) + "px";
      var left = rect.left + rect.width / 2 - tip.offsetWidth / 2;
      left = Math.max(8, Math.min(left, window.innerWidth - tip.offsetWidth - 8));
      tip.style.left = left + "px";
    } else {
      tip.style.top = top + "px";
      tip.style.left = (rect.right + 10) + "px";
    }
  }
  function hide() { tip.hidden = true; }

  document.querySelectorAll("[data-tooltip]").forEach(function (link) {
    link.addEventListener("mouseenter", function () { show(link); });
    link.addEventListener("mouseleave", hide);
    link.addEventListener("focus", function () { show(link); });
    link.addEventListener("blur", hide);
  });
  /* Hide on scroll, but not the scroll that brought the link
     into view just before hover (Playwright hover and keyboard
     focus both scroll first, and that scroll event can land
     after mouseenter, hiding a tooltip nobody dismissed). */
  window.addEventListener("scroll", function () {
    if (Date.now() - shownAt > 300) hide();
  }, true);
})();
