/* Shell height from the visual viewport: the actual visible area,
   accounting for mobile browser toolbars and the on-screen
   keyboard, which CSS viewport units only approximate. Sets
   --app-height; sidebar.css falls back to 100svh without JS. */
(function () {
  var vv = window.visualViewport;
  if (!vv) return;
  var last = 0;
  function apply() {
    /* Pinch zoom changes the visual viewport too; resizing the
       shell mid-zoom thrashes layout, so only track at scale 1. */
    if (vv.scale && Math.abs(vv.scale - 1) > 0.01) return;
    var h = Math.round(vv.height);
    /* Brave's bottom toolbar can sit inside the reported visual
       viewport, which would push the footer under it again. Cap
       at the small-viewport height, measured with a probe, so the
       footer is never below the visible area. */
    var probe = document.createElement("div");
    probe.style.cssText = "position:fixed;height:100svh;visibility:hidden";
    document.body.appendChild(probe);
    var svh = probe.getBoundingClientRect().height;
    probe.remove();
    if (svh && h > svh) h = Math.round(svh);
    if (!h || Math.abs(h - last) < 2) return;
    last = h;
    document.documentElement.style.setProperty("--app-height", h + "px");
  }
  if (location.hash === "#debug") {
    /* Diagnostic readout for viewport sizing on real devices:
       open the page with #debug and screenshot the footer. */
    window.addEventListener("load", function () {
      var probe = document.createElement("div");
      probe.style.cssText = "position:fixed;height:100svh;visibility:hidden";
      document.body.appendChild(probe);
      var svh = Math.round(probe.getBoundingClientRect().height);
      probe.remove();
      var shell = document.querySelector(".app-wrapper");
      var footer = document.querySelector(".app-footer");
      var info = "inner " + window.innerHeight +
        " vv " + Math.round(vv.height) + "@" + Math.round(vv.offsetTop) +
        " svh " + svh +
        " shell " + Math.round(shell.getBoundingClientRect().height) +
        " footerBottom " + Math.round(footer.getBoundingClientRect().bottom) +
        " appH " + getComputedStyle(document.documentElement)
          .getPropertyValue("--app-height").trim();
      footer.textContent = info;
    });
  }
  vv.addEventListener("resize", apply);
  window.addEventListener("orientationchange", apply);
  apply();
})();
