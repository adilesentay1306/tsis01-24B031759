/* Language switching and mobile menu. Translations live in i18n-data.js. */
(function () {
  "use strict";
  var LANGS = ["kk", "ru", "en"];
  var KEY = "lang";

  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(l) { try { localStorage.setItem(KEY, l); } catch (e) { /* storage may be blocked */ } }

  function initialLang() {
    var q = new URLSearchParams(window.location.search).get("lang");
    if (LANGS.indexOf(q) !== -1) { return q; }
    var s = stored();
    if (LANGS.indexOf(s) !== -1) { return s; }
    return "en";
  }

  function applyLang(lang) {
    var dict = (window.I18N || {})[lang];
    if (!dict) { return; }
    document.documentElement.lang = lang;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var v = dict[el.getAttribute("data-i18n")];
      if (v !== undefined) { el.textContent = v; }
      else if (window.console) { console.warn("Missing translation: " + lang + " / " + el.getAttribute("data-i18n")); }
    });
    ["alt", "aria-label"].forEach(function (attr) {
      document.querySelectorAll("[data-i18n-" + attr + "]").forEach(function (el) {
        var v = dict[el.getAttribute("data-i18n-" + attr)];
        if (v !== undefined) { el.setAttribute(attr, v); }
      });
    });

    var page = document.body.getAttribute("data-page");
    if (dict["title." + page]) { document.title = dict["title." + page]; }
    var meta = document.querySelector('meta[name="description"]');
    if (meta && dict["desc." + page]) { meta.setAttribute("content", dict["desc." + page]); }

    /* Keep the language in internal links, so it survives even when localStorage is blocked. */
    document.querySelectorAll("a[href]").forEach(function (a) {
      var h = a.getAttribute("href");
      if (!/^[a-z-]+\.html(\?.*)?$/.test(h)) { return; }
      a.setAttribute("href", h.split("?")[0] + "?lang=" + lang);
    });

    document.querySelectorAll(".lang-btn").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-lang") === lang ? "true" : "false");
    });
  }

  function setLang(lang) { save(lang); applyLang(lang); }

  document.querySelectorAll(".lang-btn").forEach(function (b) {
    b.addEventListener("click", function () { setLang(b.getAttribute("data-lang")); });
  });

  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("site-nav");
  function closeMenu() { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
  menuBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && nav.classList.contains("open")) { closeMenu(); menuBtn.focus(); }
  });

  applyLang(initialLang());
})();
