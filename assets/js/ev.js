/* Elektrikli araç listesi: filtre, sıralama, sayfalı gösterim. Veri: window.EVS (assets/data/evs.js) */
(function () {
  var D = window.EVS || [];
  var $ = function (id) { return document.getElementById(id); };
  var PAGE = 30, shown = PAGE, rows = [];
  var sel = { b: "", f: "", m: "" };   // seçili marka / model ailesi / versiyon

  var BODY = { SUV: "SUV", Hatchback: "Hatchback", Sedan: "Sedan", Liftback: "Liftback", Station: "Station wagon",
    SPV: "Van / MPV", MPV: "MPV", Cabrio: "Cabrio", Coupe: "Coupé" };
  var DRIVE = { AWD: "Dört çeker", FWD: "Önden çekiş", RWD: "Arkadan itiş" };
  var HP = { s: ["Standart", "hp"], o: ["Opsiyonel", "hp"], v: ["Ülkeye göre", "hp"], y: ["Var", "hp"], n: ["Yok", "no"], "?": ["Bilinmiyor", ""] };

  function n(v, dec) {
    if (v === null || v === undefined || v === 0) return "—";
    return v.toLocaleString("tr-TR", { minimumFractionDigits: dec || 0, maximumFractionDigits: dec || 0 });
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function norm(s) { return s.toLocaleLowerCase("tr-TR").replace(/[^a-z0-9ğüşıöç]+/g, " ").trim(); }
  D.forEach(function (x) { x._q = norm(x.b + " " + x.m + " " + (x.v || "")); });

  // marka ve kasa seçenekleri
  var brands = {}, bodies = {};
  D.forEach(function (x) { brands[x.b] = 1; if (x.bd) bodies[x.bd] = (bodies[x.bd] || 0) + 1; });
  var BRANDS = Object.keys(brands).sort(function (a, b) { return a.localeCompare(b, "tr", { sensitivity: "base" }); });
  Object.keys(BODY).forEach(function (k) {
    if (!bodies[k]) return;
    $("fbody").insertAdjacentHTML("beforeend", '<label class="chip"><input type="checkbox" value="' + k + '"><span>' + BODY[k] + "</span></label>");
  });

  // URL parametreleri
  var P = new URLSearchParams(location.search);
  function findBrand(q) { return BRANDS.filter(function (b) { return b.toLocaleLowerCase("tr") === String(q).toLocaleLowerCase("tr"); })[0] || ""; }
  if (P.get("marka")) sel.b = findBrand(P.get("marka"));
  if (sel.b && P.get("model")) sel.f = P.get("model");
  if (sel.f && P.get("versiyon")) sel.m = P.get("versiyon");
  if (P.get("q")) {
    var q = P.get("q"), exact = findBrand(q);
    if (exact) sel.b = exact; else $("fq").value = q;
  }
  // sadece üretimden kalkmış bir model istendiyse durum filtresini genişlet
  if (sel.b && !D.some(function (x) { return x.b === sel.b && (!sel.f || x.fa === sel.f) && x.s !== "a"; }))
    checks("fstatus").forEach(function (c) { c.checked = true; });
  if (P.get("hp") === "1") $("fhp").checked = true;
  if (P.get("sort")) $("fsort").value = P.get("sort");
  if (P.get("status") === "all") checks("fstatus").forEach(function (c) { c.checked = true; });

  function checks(id) { return Array.prototype.slice.call($(id).querySelectorAll("input")); }
  function vals(id) { return checks(id).filter(function (c) { return c.checked; }).map(function (c) { return c.value; }); }

  var SORT = {
    "new": [function (x) { return x.df || 0; }, -1],
    range: [function (x) { return x.r || 0; }, -1],
    eff: [function (x) { return x.e || 9999; }, 1],
    batt: [function (x) { return x.bt || 0; }, -1],
    fast: [function (x) { return x.f || 0; }, -1],
    accel: [function (x) { return x.ac || 99; }, 1],
    weight: [function (x) { return x.w || 99999; }, 1],
    tow: [function (x) { return x.t || 0; }, -1],
    cargo: [function (x) { return x.c || 0; }, -1],
    onestop: [function (x) { return x.o || 0; }, -1]
  };
  var HI = { range: "r", eff: "e", batt: "bt", fast: "f", accel: "ac", weight: "w", tow: "t", cargo: "c", onestop: "o" };

  function apply() {
    var q = norm($("fq").value), st = vals("fstatus"), bd = vals("fbody"), dr = vals("fdrive"),
      minR = +$("frange").value, minB = +$("fbatt").value, minF = +$("ffast").value,
      hp = $("fhp").checked, v2l = $("fv2l").checked, tow = $("ftow").checked, s7 = $("f7").checked;
    $("frangeV").textContent = minR ? minR + " km+" : "Hepsi";
    $("fbattV").textContent = minB ? minB + " kWh+" : "Hepsi";
    $("ffastV").textContent = minF ? minF + " kW+" : "Hepsi";
    var words = q ? q.split(" ") : [];
    var base = D.filter(function (x) {
      if (st.length && st.indexOf(x.s) < 0) return false;
      if (bd.length && bd.indexOf(x.bd) < 0) return false;
      if (dr.length && dr.indexOf(x.d) < 0) return false;
      if (hp && "soyv".indexOf(x.hp) < 0) return false;
      if (v2l && !x.v2l) return false;
      if (tow && !x.t) return false;
      if (s7 && !(x.se >= 7)) return false;
      if (minR && !(x.r >= minR)) return false;
      if (minB && !(x.bt >= minB)) return false;
      if (minF && !(x.f >= minF)) return false;
      for (var i = 0; i < words.length; i++) if (x._q.indexOf(words[i]) < 0) return false;
      return true;
    });
    renderTree(base);
    rows = base.filter(function (x) {
      return (!sel.b || x.b === sel.b) && (!sel.f || x.fa === sel.f) && (!sel.m || x.m === sel.m);
    });
    renderPath();
    syncUrl();
    var key = $("fsort").value;
    if (key === "az") rows.sort(function (a, b) { return (a.b + a.m).localeCompare(b.b + b.m, "tr"); });
    else { var f = SORT[key] || SORT["new"]; rows.sort(function (a, b) { return (f[0](a) - f[0](b)) * f[1]; }); }
    shown = PAGE;
    render();
  }

  function cell(lab, val, unit, hi) {
    return "<div" + (hi ? ' class="hi"' : "") + "><dt>" + lab + "</dt><dd>" + val + (val !== "—" && unit ? "<small>" + unit + "</small>" : "") + "</dd></div>";
  }

  function item(x) {
    var hk = HI[$("fsort").value], hp = HP[x.hp] || HP["?"], cls = { c: "current", a: "archive", u: "upcoming" }[x.s];
    var b = '<span class="badge">' + DRIVE[x.d] + "</span>" + (x.bd ? '<span class="badge">' + (BODY[x.bd] || x.bd) + "</span>" : "") +
      (x.se ? '<span class="badge">' + x.se + " koltuk</span>" : "") + (x.ch ? '<span class="badge">' + x.ch.replace("NCM", "NMC") + "</span>" : "") +
      (x.v2l ? '<span class="badge hp">V2L</span>' : "") + (x.v2g ? '<span class="badge hp">V2G</span>' : "") +
      (x.st ? '<span class="badge">Euro NCAP ' + x.st + "★</span>" : "");
    return '<article class="ev-item"><a class="ev-item__img" href="arac/' + x.u + '"><img src="assets/img/ev/' + x.i + '-k.jpg" alt="' + esc(x.b + " " + x.m) + '" loading="lazy" width="448" height="252" onerror="this.remove()"></a>' +
      '<div><h2 class="ev-item__t"><a href="arac/' + x.u + '">' + esc(x.b + " " + x.m) + "</a>" + (x.v ? " <small>" + esc(x.v) + "</small>" : "") + "</h2>" +
      '<p class="avail ' + cls + '">' + esc(x.a) + "</p>" + '<div class="badges">' + b + "</div>" +
      '<dl class="specs">' +
      cell("Menzil", n(x.r), "km", hk === "r") + cell("Verimlilik", n(x.e), "Wh/km", hk === "e") +
      cell("Ağırlık", n(x.w), "kg", hk === "w") + cell("0–100", n(x.ac, 1), "sn", hk === "ac") +
      cell("1 durak", n(x.o), "km", hk === "o") + cell("Batarya", n(x.bt, x.bt % 1 ? 1 : 0), "kWh", hk === "bt") +
      cell("Hızlı şarj", n(x.f), "kW", hk === "f") + cell("Çekme", x.t ? n(x.t) : "Yok", x.t ? "kg" : "", hk === "t") +
      cell("Bagaj", n(x.c), "L", hk === "c") +
      '<div><dt>Isı pompası</dt><dd><span class="hpv ' + hp[1] + '">' + hp[0] + "</span></dd></div>" +
      "</dl></div></article>";
  }

  function render() {
    $("cnt").textContent = rows.length.toLocaleString("tr-TR");
    $("fshow").textContent = rows.length.toLocaleString("tr-TR") + " sonucu göster";
    $("cntLab").textContent = sel.b ? " " + [sel.b, sel.f, sel.m && sel.m.indexOf(sel.f) === 0 ? sel.m.slice(sel.f.length).trim() : sel.m].filter(Boolean).join(" ") + " aracı" : " araç";
    $("list").innerHTML = rows.length ? rows.slice(0, shown).map(item).join("")
      : '<div class="ev-empty"><p>Bu filtrelerle eşleşen araç yok.</p><button class="btn btn--ghost" type="button" onclick="document.getElementById(\'freset\').click()">Filtreleri temizle</button></div>';
    $("more").parentNode.style.display = rows.length > shown ? "" : "none";
    $("more").textContent = "Daha fazla göster (" + Math.min(PAGE, rows.length - shown) + ")";
  }

  $("more").addEventListener("click", function () { shown += PAGE; render(); });
  /* ---------- marka → model → versiyon ağacı ---------- */
  var lastBase = [];
  function count(list, key) { var o = {}; list.forEach(function (x) { o[x[key]] = (o[x[key]] || 0) + 1; }); return o; }
  function node(level, val, label, n, open, selected, extra) {
    return '<li class="tree__' + level + (open ? " open" : "") + '" role="treeitem" aria-expanded="' + (open ? "true" : "false") + '">' +
      '<button type="button" data-l="' + level + '" data-v="' + esc(val) + '"' + (selected ? ' class="on" aria-current="true"' : "") + ">" +
      '<span class="tree__lab">' + esc(label) + "</span><span class=\"tree__n\">" + n + "</span></button>" + (extra || "") + "</li>";
  }
  function renderTree(base) {
    lastBase = base;
    var bq = norm($("fbq").value), byB = count(base, "b"), html = "";
    BRANDS.forEach(function (b) {
      var nb = byB[b] || 0, isSel = sel.b === b;
      if (!isSel && (!nb || (bq && norm(b).indexOf(bq) < 0))) return;
      var sub = "";
      if (isSel) {
        var inB = base.filter(function (x) { return x.b === b; }), byF = count(inB, "fa");
        var fams = Object.keys(byF); if (sel.f && fams.indexOf(sel.f) < 0) fams.push(sel.f);
        fams.sort(function (a, c) { return a.localeCompare(c, "tr", { numeric: true }); });
        sub = '<ul role="group">' + fams.map(function (f) {
          var vs = "";
          if (sel.f === f) {
            var inF = inB.filter(function (x) { return x.fa === f; }), byM = count(inF, "m");
            var ms = Object.keys(byM); if (sel.m && ms.indexOf(sel.m) < 0) ms.push(sel.m);
            ms.sort(function (a, c) { return a.localeCompare(c, "tr", { numeric: true }); });
            vs = '<ul role="group">' + ms.map(function (m) {
              var lab = m.indexOf(f) === 0 && m.length > f.length ? m.slice(f.length).trim() : m;
              return node("m", m, lab, byM[m] || 0, false, sel.m === m);
            }).join("") + "</ul>";
          }
          return node("f", f, f, byF[f] || 0, sel.f === f, sel.f === f && !sel.m, vs);
        }).join("") + "</ul>";
      }
      html += node("b", b, b, nb, isSel, isSel && !sel.f, sub);
    });
    $("tree").innerHTML = html || '<li class="tree__empty">Eşleşen marka yok</li>';
  }
  function choose(l, v) {
    if (l === "b") sel = sel.b === v && !sel.f ? { b: "", f: "", m: "" } : { b: v, f: "", m: "" };
    else if (l === "f") sel = { b: sel.b, f: sel.f === v && !sel.m ? "" : v, m: "" };
    else sel = { b: sel.b, f: sel.f, m: sel.m === v ? "" : v };
    if (l === "b" && sel.b) $("fbq").value = "";
    apply();
    var on = $("tree").querySelector("button.on");
    if (on) on.scrollIntoView({ block: "nearest" });
  }
  $("tree").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-l]"); if (b) choose(b.dataset.l, b.dataset.v);
  });
  function renderPath() {
    if (!sel.b) { $("path").innerHTML = ""; return; }
    var parts = ['<a href="#" data-up="0">Tüm markalar</a>', '<a href="#" data-up="1">' + esc(sel.b) + "</a>"];
    if (sel.f) parts.push('<a href="#" data-up="2">' + esc(sel.f) + "</a>");
    if (sel.m) parts.push("<span>" + esc(sel.m) + "</span>");
    $("path").innerHTML = parts.join("") + '<button type="button" class="ev-path__x" data-up="0" aria-label="Seçimi kaldır">Seçimi kaldır ×</button>';
  }
  $("path").addEventListener("click", function (e) {
    var a = e.target.closest("[data-up]"); if (!a) return; e.preventDefault();
    var u = +a.dataset.up;
    sel = { b: u >= 1 ? sel.b : "", f: u >= 2 ? sel.f : "", m: "" };
    apply();
  });
  function syncUrl() {
    var p = new URLSearchParams(location.search);
    ["q", "marka", "model", "versiyon"].forEach(function (k) { p.delete(k); });
    if (sel.b) p.set("marka", sel.b); if (sel.f) p.set("model", sel.f); if (sel.m) p.set("versiyon", sel.m);
    var s = p.toString();
    history.replaceState(null, "", location.pathname + (s ? "?" + s : ""));
  }

  $("filters").addEventListener("input", function (e) { if (e.target.id === "fbq") renderTree(lastBase); else apply(); });
  $("filters").addEventListener("change", function (e) { if (e.target.id !== "fbq") apply(); });
  $("fbq").addEventListener("keydown", function (e) {
    if (e.key !== "Enter") return; e.preventDefault();
    var first = $("tree").querySelector("button[data-l=b]"); if (first) choose("b", first.dataset.v);
  });
  $("fsort").addEventListener("change", apply);
  $("freset").addEventListener("click", function () {
    $("filters").querySelectorAll("input").forEach(function (i) {
      if (i.type === "checkbox") i.checked = i.closest("#fstatus") ? i.value !== "a" : false; else i.value = i.type === "range" ? 0 : "";
    });
    sel = { b: "", f: "", m: "" };
    apply();
  });
  $("ftoggle").addEventListener("click", function () {
    if ($("filters").classList.toggle("open")) $("filters").scrollIntoView({ behavior: "smooth", block: "start" });
  });
  $("fshow").addEventListener("click", function () {
    $("filters").classList.remove("open");
    $("cnt").closest(".ev-bar").scrollIntoView({ behavior: "smooth", block: "start" });
  });
  apply();
  var on0 = $("tree").querySelector("button.on") || $("tree").querySelector(".open > button");
  if (on0) $("tree").scrollTop = on0.offsetTop - 40;
})();
