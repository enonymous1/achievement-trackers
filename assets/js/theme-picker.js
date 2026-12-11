/* Theme picker, shared by the hub, game and How pages.
   The before-first-paint fragment (tools/fragments/theme_head.html)
   sets the initial mode/theme; this script owns the dropdown and
   live OS changes. The stored value is always the mode
   (light/dark/auto), so Auto keeps following the system instead
   of freezing whatever the OS happened to resolve to. */
(function () {
  var button = document.getElementById("theme-picker");
  if (!button) return;
  var menu = button.parentElement.querySelector(".theme-menu");
  var options = Array.prototype.slice.call(
    menu.querySelectorAll(".theme-option"));
  var icon = button.querySelector("[data-theme-icon]");
  var media = window.matchMedia("(prefers-color-scheme: dark)");
  var labels = { light: "Light", dark: "Dark", auto: "Auto" };
  var icons = {
    light: "bi bi-sun-fill",
    dark: "bi bi-moon-fill",
    auto: "bi bi-circle-half"
  };

  function normalizeMode(value) {
    return value === "light" || value === "dark" || value === "auto"
      ? value : "auto";
  }
  function currentMode() {
    return normalizeMode(
      document.documentElement.getAttribute("data-theme-mode"));
  }
  function apply(mode) {
    mode = normalizeMode(mode);
    var resolved = mode === "auto"
      ? (media.matches ? "dark" : "light") : mode;
    document.documentElement.setAttribute("data-theme-mode", mode);
    document.documentElement.setAttribute("data-bs-theme", resolved);
    document.documentElement.style.colorScheme = resolved;
    if (icon) icon.className = icons[mode];
    button.setAttribute("aria-label", "Theme: " + labels[mode]);
    button.setAttribute("title", "Theme: " + labels[mode]);
    options.forEach(function (option) {
      var active = option.getAttribute("data-theme-mode") === mode;
      option.setAttribute("aria-checked", active ? "true" : "false");
      option.classList.toggle("active", active);
    });
  }
  function isOpen() {
    return menu.classList.contains("show");
  }
  function openMenu(focusChecked) {
    menu.classList.add("show");
    button.setAttribute("aria-expanded", "true");
    if (focusChecked) {
      var checked = options.filter(function (option) {
        return option.getAttribute("aria-checked") === "true";
      })[0] || options[0];
      checked.focus();
    }
  }
  function closeMenu(returnFocus) {
    menu.classList.remove("show");
    button.setAttribute("aria-expanded", "false");
    if (returnFocus) button.focus();
  }

  button.addEventListener("click", function () {
    if (isOpen()) closeMenu(false);
    else openMenu(false);
  });
  button.addEventListener("keydown", function (event) {
    /* Bootstrap's dropdown data-api also listens for menu keys and
       assumes a data-bs-toggle toggle; this picker manages its own
       menu, so keep those keys from reaching it. */
    event.stopPropagation();
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      openMenu(true);
    } else if (event.key === "Escape" && isOpen()) {
      event.preventDefault();
      closeMenu(true);
    }
  });
  options.forEach(function (option, index) {
    option.addEventListener("click", function () {
      var mode = option.getAttribute("data-theme-mode");
      try { localStorage.setItem("at-theme", mode); } catch (e) {}
      apply(mode);
      closeMenu(true);
    });
    option.addEventListener("keydown", function (event) {
      event.stopPropagation();
      var next = null;
      if (event.key === "ArrowDown") next = options[(index + 1) % options.length];
      else if (event.key === "ArrowUp") {
        next = options[(index - 1 + options.length) % options.length];
      } else if (event.key === "Home") next = options[0];
      else if (event.key === "End") next = options[options.length - 1];
      else if (event.key === "Escape") {
        event.preventDefault();
        closeMenu(true);
        return;
      } else if (event.key === "Tab") {
        closeMenu(false);
        return;
      }
      if (next) {
        event.preventDefault();
        next.focus();
      }
    });
  });
  document.addEventListener("click", function (event) {
    if (isOpen() && !button.parentElement.contains(event.target)) {
      closeMenu(false);
    }
  });
  function onSystemChange() {
    if (currentMode() === "auto") apply("auto");
  }
  if (media.addEventListener) media.addEventListener("change", onSystemChange);
  else if (media.addListener) media.addListener(onSystemChange);

  apply(currentMode());
})();
