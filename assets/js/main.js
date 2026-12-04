/* yenipil — ortak etkileşimler: menü, arama, bölüm takibi */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };

  function toggle(btn, el, focusSel) {
    if (!btn || !el) return;
    btn.addEventListener("click", function () {
      var open = el.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      if (open && focusSel) { var f = el.querySelector(focusSel); if (f) f.focus(); }
    });
  }
  toggle($("menuBtn"), $("nav"));
  toggle($("searchBtn"), $("searchPop"), "input");
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") ["nav", "searchPop"].forEach(function (id) { var el = $(id); if (el) el.classList.remove("open"); });
  });

  /* İçindekiler ve araç sekmeleri: görünen bölümü işaretle */
  var links = document.querySelectorAll(".toc a[href^='#'], .car-nav a[href^='#']");
  if (links.length && "IntersectionObserver" in window) {
    var map = {};
    links.forEach(function (a) { var t = document.getElementById(a.getAttribute("href").slice(1)); if (t) (map[t.id] = map[t.id] || []).push(a); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) { a.classList.remove("on"); });
        (map[e.target.id] || []).forEach(function (a) {
          a.classList.add("on");
          var bar = a.closest(".car-nav .wrap");
          if (bar) bar.scrollTo({ left: a.offsetLeft - 40, behavior: "smooth" });
        });
      });
    }, { rootMargin: "-140px 0px -60% 0px" });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }
})();
