/* Progressive enhancement: adds accessible copy buttons to code blocks and [data-copy] elements.
   No dependencies. Include with a script tag (defer) pointing at this file
   Styles live in components.css (.copy-btn, .code-block). */
(function () {
  "use strict";
  var ICON_COPY = '<svg viewBox="0 -960 960 960" width="18" height="18" fill="currentColor" aria-hidden="true" focusable="false"><path d="M360-240q-33 0-56.5-23.5T280-320v-480q0-33 23.5-56.5T360-880h360q33 0 56.5 23.5T800-800v480q0 33-23.5 56.5T720-240H360Zm0-80h360v-480H360v480ZM200-80q-33 0-56.5-23.5T120-160v-560h80v560h440v80H200Zm160-240v-480 480Z"/></svg>';
  var ICON_CHECK = '<svg viewBox="0 -960 960 960" width="18" height="18" fill="currentColor" aria-hidden="true" focusable="false"><path d="M382-240 154-468l57-57 171 171 367-367 57 57-424 424Z"/></svg>';
  var live = document.createElement("div");
  live.setAttribute("role", "status"); live.setAttribute("aria-live", "polite");
  live.style.cssText = "position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap";

  function textOf(el) {
    var t = el.getAttribute("data-copy-text");
    if (t == null) t = (el.querySelector("code") || el).textContent;
    t = t.replace(/\n$/, "");
    if (el.hasAttribute("data-strip-prompt") || /^\s*\$ /m.test(t) && el.hasAttribute("data-shell")) t = t.replace(/^\s*[$#] /gm, "");
    return t;
  }
  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (res, rej) {
      var ta = document.createElement("textarea"); ta.value = text; ta.setAttribute("readonly", "");
      ta.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy") ? res() : rej(); } catch (e) { rej(e); } document.body.removeChild(ta);
    });
  }
  function makeButton(getText, label) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "copy-btn"; b.setAttribute("aria-label", label || "Copy to clipboard");
    b.innerHTML = ICON_COPY + '<span class="copy-btn__label">Copy</span>';
    b.addEventListener("click", function () {
      copy(getText()).then(function () {
        b.innerHTML = ICON_CHECK + '<span class="copy-btn__label">Copied</span>'; b.setAttribute("data-state", "copied");
        live.textContent = "Copied to clipboard";
      }, function () { live.textContent = "Copy failed. Select the text and copy manually."; });
      setTimeout(function () { b.innerHTML = ICON_COPY + '<span class="copy-btn__label">Copy</span>'; b.removeAttribute("data-state"); }, 1800);
    });
    return b;
  }
  function init() {
    document.body.appendChild(live);
    document.querySelectorAll("pre").forEach(function (pre) {
      if (pre.closest(".code-block") || pre.hasAttribute("data-no-copy")) return;
      var wrap = document.createElement("div"); wrap.className = "code-block";
      pre.parentNode.insertBefore(wrap, pre); wrap.appendChild(pre);
      wrap.appendChild(makeButton(function () { return textOf(pre); }, "Copy code"));
    });
    document.querySelectorAll("[data-copy]").forEach(function (el) {
      if (el.querySelector(".copy-btn") || el.matches("pre")) return;
      el.classList.add("copyable");
      el.appendChild(makeButton(function () { return textOf(el); }, "Copy " + (el.getAttribute("data-copy") || "value")));
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
