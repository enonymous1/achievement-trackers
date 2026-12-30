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
    if (!h || Math.abs(h - last) < 2) return;
    last = h;
    document.documentElement.style.setProperty("--app-height", h + "px");
  }
  vv.addEventListener("resize", apply);
  window.addEventListener("orientationchange", apply);
  apply();
})();
