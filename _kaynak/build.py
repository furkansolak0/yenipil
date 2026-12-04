"""Siteyi üretir: python3 -I _kaynak/build.py (yenipil klasöründen ya da herhangi bir yerden)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ev
import sayfalar
from sablon import page

PROJECT = os.path.dirname(HERE)


def write(rel, html):
    p = os.path.join(PROJECT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(html)


def ev_list_page(n_total, n_current):
    body = f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs"><a href="index.html">Ana sayfa</a><span>Elektrikli araçlar</span></nav>
  <h1>Elektrikli araç veritabanı</h1>
  <p class="dek">{str(n_total)[:-3]}.{str(n_total)[-3:]} elektrikli otomobil, {n_current} tanesi şu an satışta. Gerçek menzil, verimlilik, hızlı şarj, ısı pompası, çekme kapasitesi ve bagaj; hepsi tek listede. Filtrele, sırala, ayrıntı için araca tıkla.</p>
</div></section>
<div class="wrap ev-layout">
  <aside class="filters" id="filters" aria-label="Filtreler">
    <div class="f-group"><span class="f-t">Marka / model</span>
      <input class="f-input f-input--sm" id="fbq" type="search" placeholder="Marka ara…" aria-label="Marka ara" autocomplete="off">
      <ul class="tree" id="tree" role="tree" aria-label="Markalar ve modeller"></ul></div>
    <div class="f-group"><label for="fq">Serbest arama</label><input class="f-input" id="fq" type="search" placeholder="Örn. AWD, 77 kWh, Long Range"></div>
    <div class="f-group"><span class="f-t">Durum</span><div class="chips" id="fstatus">
      <label class="chip"><input type="checkbox" value="c" checked><span>Satışta</span></label>
      <label class="chip"><input type="checkbox" value="u" checked><span>Yakında</span></label>
      <label class="chip"><input type="checkbox" value="a"><span>Üretimden kalkan</span></label></div></div>
    <div class="f-group"><span class="f-t">Kasa tipi</span><div class="chips" id="fbody"></div></div>
    <div class="f-group"><span class="f-t">Çekiş</span><div class="chips" id="fdrive">
      <label class="chip"><input type="checkbox" value="FWD"><span>Önden</span></label>
      <label class="chip"><input type="checkbox" value="RWD"><span>Arkadan</span></label>
      <label class="chip"><input type="checkbox" value="AWD"><span>Dört çeker</span></label></div></div>
    <div class="f-group"><span class="f-t">Donanım</span><div class="chips">
      <label class="chip"><input type="checkbox" id="fhp"><span>Isı pompası</span></label>
      <label class="chip"><input type="checkbox" id="fv2l"><span>V2L</span></label>
      <label class="chip"><input type="checkbox" id="ftow"><span>Çeki demiri</span></label>
      <label class="chip"><input type="checkbox" id="f7"><span>7+ koltuk</span></label></div></div>
    <div class="f-group"><label for="frange">En az gerçek menzil</label><input id="frange" type="range" min="0" max="700" step="25" value="0">
      <div class="range-row"><span>0 km</span><b id="frangeV">Hepsi</b></div></div>
    <div class="f-group"><label for="fbatt">En az batarya</label><input id="fbatt" type="range" min="0" max="120" step="5" value="0">
      <div class="range-row"><span>0 kWh</span><b id="fbattV">Hepsi</b></div></div>
    <div class="f-group"><label for="ffast">En az hızlı şarj (ort.)</label><input id="ffast" type="range" min="0" max="300" step="10" value="0">
      <div class="range-row"><span>0 kW</span><b id="ffastV">Hepsi</b></div></div>
    <button class="btn btn--ghost f-reset" id="freset" type="button">Filtreleri temizle</button>
    <button class="btn btn--accent f-show" id="fshow" type="button">Sonuçları göster</button>
  </aside>
  <div>
    <div class="ev-bar">
      <p class="count"><b id="cnt">0</b><span id="cntLab"> araç</span></p>
      <div class="right">
        <button class="btn btn--ghost f-toggle" id="ftoggle" type="button">Filtreler</button>
        <label class="sr" for="fsort">Sırala</label>
        <select class="f-select" id="fsort">
          <option value="new">En yeni</option><option value="range">Menzil (en uzun)</option>
          <option value="eff">Verimlilik (en iyi)</option><option value="batt">Batarya (en büyük)</option>
          <option value="fast">Hızlı şarj (en hızlı)</option><option value="accel">0–100 (en hızlı)</option>
          <option value="weight">Ağırlık (en hafif)</option><option value="tow">Çekme (en yüksek)</option>
          <option value="cargo">Bagaj (en büyük)</option><option value="onestop">1 durak menzil</option>
          <option value="az">Marka A–Z</option></select>
      </div>
    </div>
    <nav class="ev-path" id="path" aria-label="Seçim"></nav>
    <div id="list"></div>
    <div class="ev-more"><button class="btn btn--accent" id="more" type="button">Daha fazla göster</button></div>
    <p class="credit">Veriler EV Database (ev-database.org) kaynaklıdır; menzil ve tüketim değerleri gerçek kullanım tahminidir. Fiyat gösterilmez.</p>
  </div>
</div>'''
    return page("Elektrikli araç veritabanı: menzil, şarj, ısı pompası",
                f"{n_total} elektrikli otomobilin gerçek menzili, batarya kapasitesi, hızlı şarj gücü, ısı pompası ve tüm teknik verileri.",
                body, active="araclar",
                scripts='<script src="assets/data/evs.js"></script><script src="assets/js/ev.js"></script>')


def main():
    S, D = ev.build(PROJECT, os.path.join(HERE, "veri"))
    write("elektrikli-araclar.html", ev_list_page(len(S), sum(1 for s in S if s["s"] == "c")))
    sayfalar.build_all(S, write)
    print(f"{len(S)} araç sayfası, {len(D)} detaylı")


if __name__ == "__main__":
    main()
