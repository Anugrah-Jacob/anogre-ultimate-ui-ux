/* Demo helpers: icon sprite, theme toggle, loader simulations. No dependencies. */
(function () {
  "use strict";
  var S = '<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true"><defs>' +
    '<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></symbol>' +
    '<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>' +
    '<symbol id="i-check" viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></symbol>' +
    '<symbol id="i-copy" viewBox="0 0 24 24"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></symbol>' +
    '<symbol id="i-close" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></symbol>' +
    '<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>' +
    '<symbol id="i-bell" viewBox="0 0 24 24"><path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 7H4s2-1 2-7z"/><path d="M10 20a2 2 0 0 0 4 0"/></symbol>' +
    '<symbol id="i-chart" viewBox="0 0 24 24"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/></symbol>' +
    '<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/></symbol>' +
    '<symbol id="i-bolt" viewBox="0 0 24 24"><path d="M13 3L5 14h6l-1 7 8-11h-6z"/></symbol>' +
    '<symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><path d="M16 5.5a3 3 0 0 1 0 5.5M18 15c2 .6 3 2.2 3 5"/></symbol>' +
    '<symbol id="i-sliders" viewBox="0 0 24 24"><path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/></symbol>' +
    '<symbol id="i-home" viewBox="0 0 24 24"><path d="M4 11l8-7 8 7v9H4z"/></symbol>' +
    '<symbol id="i-doc" viewBox="0 0 24 24"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></symbol>' +
    '<symbol id="i-code" viewBox="0 0 24 24"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4"/></symbol>' +
    '<symbol id="i-layers" viewBox="0 0 24 24"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></symbol>' +
    '<symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></symbol>' +
    '<symbol id="i-moon" viewBox="0 0 24 24"><path d="M20 14A8 8 0 1 1 10 4a6 6 0 0 0 10 10z"/></symbol>' +
    '<symbol id="i-eye" viewBox="0 0 24 24"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></symbol>' +
    '<symbol id="i-type" viewBox="0 0 24 24"><path d="M5 6V4h14v2M12 4v16M9 20h6"/></symbol>' +
    '<symbol id="i-play" viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z"/></symbol>' +
    '<symbol id="i-filter" viewBox="0 0 24 24"><path d="M3 5h18l-7 8v6l-4-2v-4z"/></symbol>' +
    '<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>' +
    '</defs></svg>';
  var d = document.createElement("div"); d.innerHTML = S; document.body.insertBefore(d.firstChild, document.body.firstChild);
  window.icon = function (n) { return '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-' + n + '"/></svg>'; };
  document.querySelectorAll("[data-icon]").forEach(function (el) { el.insertAdjacentHTML("afterbegin", icon(el.dataset.icon)); });

  var tb = document.getElementById("theme-toggle");
  if (tb) tb.addEventListener("click", function () {
    var r = document.documentElement, dark = (r.dataset.theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")) === "dark";
    r.dataset.theme = dark ? "light" : "dark"; tb.setAttribute("aria-pressed", String(!dark));
  });

  /* Loader simulation: elements [data-loader] hold .when-loading / .when-loaded children. */
  window.simulateLoad = function (el, ms, done) {
    var status = el.querySelector(".status-line");
    el.setAttribute("aria-busy", "true"); if (status) status.textContent = "Loading...";
    clearTimeout(el._t);
    el._t = setTimeout(function () {
      el.setAttribute("aria-busy", "false"); if (status) status.textContent = "Loaded.";
      if (done) done(); var c = el.querySelector(".when-loaded"); if (c) { c.classList.remove("fade-in"); void c.offsetWidth; c.classList.add("fade-in"); }
    }, ms);
  };
  document.querySelectorAll("[data-reload]").forEach(function (b) {
    b.addEventListener("click", function () { var t = document.getElementById(b.dataset.reload); if (t) simulateLoad(t, +(b.dataset.ms || 1500)); });
  });
  document.querySelectorAll("[data-loader]").forEach(function (el) { simulateLoad(el, 900 + Math.random() * 600); });

  /* Busy buttons: keep width, show spinner, restore. */
  document.querySelectorAll("[data-busy-demo]").forEach(function (b) {
    b.addEventListener("click", function () {
      var w = b.offsetWidth, html = b.innerHTML; b.style.minInlineSize = w + "px"; b.setAttribute("aria-busy", "true"); b.disabled = true;
      setTimeout(function () { b.removeAttribute("aria-busy"); b.disabled = false; var s = document.getElementById(b.dataset.busyDemo); if (s) s.textContent = "Saved just now."; }, 1400);
    });
  });
})();
