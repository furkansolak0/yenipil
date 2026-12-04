"""Ana sayfa, haberler, haber detayları, rehberler, makale, sözlük ve hakkında sayfaları."""
import json, os, re
from html import escape
from sablon import page
from haberler import HABERLER, KAT

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
ESKI = json.load(open(os.path.join(HERE, "veri", "eski_icerik.json"), encoding="utf-8"))

MAKALE = {
    "slug": "ev-batarya-omru", "kat": "Rehber · Elektrikli araç", "tarih_tr": "4 Aralık 2026", "dk": 14,
    "baslik": "Bir EV bataryası gerçekte ne zaman “ölür”?",
    "ozet": "Üreticiler 8 yıl ya da 160.000 km garanti verir. Ama kapasite kaybı doğrusal değildir ve “ölüm” diye bir an yoktur. Laboratuvar eğrilerini günlük sürüşe çevirdik.",
    "img": "omru", "img_not": "Bir elektrikli otomobilden çıkarılmış 16 kWh'lik Li-ion paket. Fotoğraf: Wolfmann, CC BY 4.0, Wikimedia Commons",
}

HABERLER = sorted(HABERLER, key=lambda h: h["tarih"], reverse=True)


def img_ok(rel):
    return os.path.exists(os.path.join(PROJECT, rel))


def h_url(h, root=""):
    return f"{root}haber/{h['slug']}.html"


def meta(h, by=True):
    b = '<span class="by">yenipil</span>' if by else ""
    return f'<p class="meta">{b}<span>{h["tarih_tr"]}</span><span>{h["dk"]} dk okuma</span></p>'


def card(h, root="", dek=True):
    return f'''<a class="card" href="{h_url(h, root)}">
  <div class="card__img"><img src="{root}assets/img/haber/{h["img"]}.jpg" alt="" loading="lazy"></div>
  <span class="tag">{KAT[h["kat"]]}</span>
  <h3 class="card__title">{escape(h["baslik"])}</h3>
  {f'<p class="card__dek">{escape(h["ozet"])}</p>' if dek else ""}
  {meta(h, by=False)}
</a>'''


def row_card(h, root=""):
    return f'''<a class="row-card" href="{h_url(h, root)}">
  <div class="card__img"><img src="{root}assets/img/haber/{h["img"]}.jpg" alt="" loading="lazy"></div>
  <div><span class="tag">{KAT[h["kat"]]}</span>
  <h3 class="card__title" style="margin-top:6px">{escape(h["baslik"])}</h3>
  <p class="card__dek" style="margin-top:8px">{escape(h["ozet"])}</p>
  <div style="margin-top:10px">{meta(h)}</div></div>
</a>'''


def popular_cars(S, root=""):
    want = [3302, 3595, 3389, 3555, 3480, 3710, 3268, 3305]
    by = {s["i"]: s for s in S}
    out = [by[i] for i in want if i in by and img_ok(f"assets/img/ev/{i}-k.jpg")]
    return out[:4]


# ---------------------------------------------------------------- ana sayfa
def index_page(S):
    top, subs, rest = HABERLER[0], HABERLER[1:4], HABERLER[4:]
    n_total = len(S)
    n_cur = sum(1 for s in S if s["s"] == "c")
    n_hp = sum(1 for s in S if s["s"] == "c" and s["hp"] in "soyv")
    cars = popular_cars(S)
    cars_html = "".join(
        f'<a href="arac/{c["u"]}"><img src="assets/img/ev/{c["i"]}-k.jpg" alt="" loading="lazy" onerror="this.style.visibility=&quot;hidden&quot;"><span>{escape(c["b"])} {escape(c["m"])}</span></a>'
        for c in cars)
    longest = sorted([s for s in S if s["s"] == "c" and s["r"]], key=lambda s: -s["r"])[:5]
    rank_range = "".join(f'<li><a href="arac/{s["u"]}">{escape(s["b"])} {escape(s["m"])} <span class="meta" style="display:inline">· {s["r"]} km</span></a></li>' for s in longest)
    eff = sorted([s for s in S if s["s"] == "c" and s["e"]], key=lambda s: s["e"])[:5]
    rank_eff = "".join(f'<li><a href="arac/{s["u"]}">{escape(s["b"])} {escape(s["m"])} <span class="meta" style="display:inline">· {s["e"]} Wh/km</span></a></li>' for s in eff)
    rehber_items = [i for sec in ESKI["rehber"] for i in sec["items"]][:6]
    body = f'''<section class="hero on-dark"><div class="wrap">
  <div class="hero__grid">
    <a class="hero__img" href="{h_url(top)}"><img src="assets/img/haber/{top["img"]}.jpg" alt=""></a>
    <div>
      <div class="hero__badge"><span class="pill">GÜNDEM</span><span class="tag">{KAT[top["kat"]]}</span></div>
      <h1 class="hero__title"><a href="{h_url(top)}">{escape(top["baslik"])}</a></h1>
      <p class="hero__dek">{escape(top["ozet"])}</p>
      {meta(top)}
    </div>
  </div>
  <div class="hero__subs">{"".join(card(h, dek=False) for h in subs)}</div>
</div></section>

<section class="section"><div class="wrap split">
  <div>
    <div class="sec-head"><h2 class="h-sec">Son haberler</h2><a class="more" href="haberler.html">Tüm haberler →</a></div>
    {"".join(row_card(h) for h in rest)}
  </div>
  <aside>
    <div class="side-box"><h3>En uzun menzil · satışta</h3><ol class="rank">{rank_range}</ol>
      <a class="more" href="elektrikli-araclar.html?sort=range" style="display:block;margin-top:12px">Listenin tamamı →</a></div>
    <div class="side-box"><h3>En verimli · satışta</h3><ol class="rank">{rank_eff}</ol>
      <a class="more" href="elektrikli-araclar.html?sort=eff" style="display:block;margin-top:12px">Listenin tamamı →</a></div>
  </aside>
</div></section>

<section class="section"><div class="wrap">
  <div class="db-band">
    <div>
      <span class="kicker on-dark">Elektrikli araç veritabanı</span>
      <h2 style="margin-top:10px">Her elektrikli otomobil, tek sayfada karşılaştırmalı.</h2>
      <p>Gerçek menzil, kış menzili, hızlı şarj eğrisi, ısı pompası, çekme kapasitesi, bagaj, Euro NCAP. Fiyat yok, pazarlama yok; sadece teknik veri.</p>
      <div class="stats">
        <div><b>{n_total:,}</b><span>araç</span></div>
        <div><b>{n_cur}</b><span>şu an satışta</span></div>
        <div><b>{n_hp}</b><span>ısı pompalı model</span></div>
      </div>
      <p style="margin-top:22px"><a class="btn btn--accent" href="elektrikli-araclar.html">Veritabanını aç</a></p>
    </div>
    <div class="cars">{cars_html}</div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="sec-head"><h2 class="h-sec">Rehberler</h2><a class="more" href="rehberler.html">Tüm rehberler →</a></div>
  <div class="grid-3">
    <a class="card" href="makale/{MAKALE["slug"]}.html">
      <div class="card__img"><img src="assets/img/haber/{MAKALE["img"]}.jpg" alt="" loading="lazy"></div>
      <span class="tag">{MAKALE["kat"]}</span>
      <h3 class="card__title">{escape(MAKALE["baslik"])}</h3>
      <p class="card__dek">{escape(MAKALE["ozet"])}</p>
    </a>
    <div class="side-box" style="grid-column:span 2"><h3>Hazırlanan dosyalar</h3>
      <ol class="rank">{"".join(f'<li><span>{escape(i["baslik"])} <span class="meta" style="display:inline">· {escape(i["ozet"])}</span></span></li>' for i in rehber_items if "makale/" not in (i["href"] or ""))[:5000]}</ol>
    </div>
  </div>
</div></section>'''.replace(f"<b>{n_total:,}</b>", f"<b>{n_total:,}</b>".replace(",", "."))
    return page("yenipil — pil, batarya ve elektrikli araç", "Pil, batarya ve elektrikli araçlar üzerine Türkçe haber, rehber ve teknik veri. 1.500'den fazla elektrikli otomobilin karşılaştırmalı teknik verisi.",
                body, active=None, full_title=True)


# ---------------------------------------------------------------- haberler
def haberler_page():
    tabs = '<a class="on" href="#" data-k="">Tümü</a>' + "".join(f'<a href="#{k}" data-k="{k}">{v}</a>' for k, v in KAT.items())
    items = "".join(f'<div data-kat="{h["kat"]}">{card(h)}</div>' for h in HABERLER)
    body = f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs"><a href="index.html">Ana sayfa</a><span>Haberler</span></nav>
  <h1>Haberler</h1>
  <p>Batarya kimyası, elektrikli araç pazarı ve enerji depolamadan gelişmeler. Her haberin altında birincil kaynağın bağlantısı var.</p>
  <nav class="tabs" id="katTabs">{tabs}</nav>
</div></section>
<section class="section"><div class="wrap"><div class="grid-3" id="haberGrid">{items}</div></div></section>
<script>
(function(){{var tabs=document.querySelectorAll('#katTabs a'),items=document.querySelectorAll('#haberGrid > div');
function show(k){{tabs.forEach(function(t){{t.classList.toggle('on',t.dataset.k===k)}});items.forEach(function(i){{i.style.display=!k||i.dataset.kat===k?'':'none'}})}}
tabs.forEach(function(t){{t.addEventListener('click',function(e){{e.preventDefault();show(t.dataset.k);history.replaceState(null,'',t.dataset.k?'#'+t.dataset.k:location.pathname)}})}});
var h=location.hash.slice(1);if(h)show(h);}})();
</script>'''
    return page("Haberler", "Batarya, elektrikli araç ve enerji depolama haberleri.", body, active="haberler")


def haber_page(h):
    root = "../"
    others = [x for x in HABERLER if x["slug"] != h["slug"]]
    same = [x for x in others if x["kat"] == h["kat"]][:3]
    more = (same + [x for x in others if x not in same])[:3]
    side = "".join(f'<li><a href="{x["slug"]}.html">{escape(x["baslik"])}</a></li>' for x in others[:5])
    src_name, src_url = h["kaynak"]
    body = f'''<section class="art-head"><div class="wrap">
  <nav class="crumbs"><a href="{root}index.html">Ana sayfa</a><a href="{root}haberler.html">Haberler</a><a href="{root}haberler.html#{h["kat"]}">{KAT[h["kat"]]}</a></nav>
  <h1 style="max-width:22ch">{escape(h["baslik"])}</h1>
  <p class="dek" style="max-width:62ch">{escape(h["ozet"])}</p>
  {meta(h)}
</div></section>
<div class="wrap">
  <figure class="art-fig"><img src="{root}assets/img/haber/{h["img"]}.jpg" alt="{escape(h["baslik"])}"><figcaption>{escape(h["img_not"])}</figcaption></figure>
  <div class="art-wrap">
    <article class="prose">{h["govde"].strip()}
      <p class="source">Kaynak: <a href="{src_url}" rel="noopener" target="_blank">{escape(src_name)}</a>. Bu haber kaynaktaki bilgilerden yararlanılarak yenipil tarafından Türkçe olarak yazılmıştır.</p>
    </article>
    <aside><div class="side-sticky">
      <div class="side-box"><h3>Diğer haberler</h3><ol class="rank">{side}</ol></div>
      <div class="side-box"><h3>Araç ara</h3><form action="{root}elektrikli-araclar.html" method="get"><input class="f-input" type="search" name="q" placeholder="Marka veya model"></form>
        <p style="font-size:14px;color:var(--mute);margin-top:10px">1.500'den fazla elektrikli otomobilin teknik verisi.</p></div>
    </div></aside>
  </div>
</div>
<section class="section" style="background:var(--white);border-top:1px solid var(--line)"><div class="wrap">
  <div class="sec-head"><h2 class="h-sec">Bunlar da ilginizi çekebilir</h2></div>
  <div class="grid-3">{"".join(card(x, root) for x in more)}</div>
</div></section>'''
    return page(h["baslik"], h["ozet"], body, root=root, active="haberler", show_trend=False,
                head_extra=f'<meta property="og:image" content="{root}assets/img/haber/{h["img"]}.jpg">')


# ---------------------------------------------------------------- rehberler
def rehberler_page():
    secs = []
    for sec in ESKI["rehber"]:
        cards = []
        for i, it in enumerate(sec["items"], 1):
            real = it["href"] and it["href"].startswith("makale/")
            if real:
                cards.append(f'''<a class="card" href="{it["href"]}"><div class="card__img"><img src="assets/img/haber/{MAKALE["img"]}.jpg" alt="" loading="lazy"></div>
<span class="tag">Yayında · {MAKALE["dk"]} dk</span><h3 class="card__title">{escape(it["baslik"])}</h3><p class="card__dek">{escape(it["ozet"])}</p></a>''')
            else:
                cards.append(f'''<div class="term"><span class="tag" style="color:var(--mute)">{i:02d} · Hazırlanıyor</span><h3 style="margin-top:6px">{escape(it["baslik"])}</h3><p>{escape(it["ozet"])}</p></div>''')
        secs.append(f'''<section class="section" id="{sec["id"]}"><div class="wrap">
  <div class="sec-head"><div><h2 class="h-sec">{escape(sec["baslik"])}</h2><p style="color:var(--text-2);margin-top:8px">{escape(sec["aciklama"])}</p></div></div>
  <div class="grid-3">{"".join(cards)}</div></div></section>''')
    tabs = "".join(f'<a href="#{s["id"]}">{escape(s["baslik"])}</a>' for s in ESKI["rehber"])
    body = f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs"><a href="index.html">Ana sayfa</a><span>Rehberler</span></nav>
  <h1>Rehberler</h1>
  <p>Her dosya bir soruyla başlar ve rakamla biter. Kimyadan şarja, ev depolamadan güvenliğe uzun okumalar.</p>
  <nav class="tabs">{tabs}</nav>
</div></section>{"".join(secs)}'''
    return page("Rehberler", "Batarya kimyaları, elektrikli araç, ev depolama, taşınabilir güç ve güvenlik rehberleri.", body, active="rehberler")


# ---------------------------------------------------------------- makale
def makale_page():
    root = "../"
    raw = open(os.path.join(HERE, "veri", "makale_ev_batarya_omru.html"), encoding="utf-8").read()
    raw = re.sub(r'^<div class="prose">|</div>\s*$', "", raw.strip())
    raw = re.sub(r'\s?class="(reveal|dropcap reveal|dropcap)"', "", raw)
    raw = raw.replace(' reveal"', '"').replace('class="diagram"', 'class="fig"').replace('class="pullquote"', "")
    raw = raw.replace('class="dtable"', "").replace('class="bul"', "")
    raw = raw.replace("#C9501F", "#00a676").replace("#9B5A35", "#5aa9e6").replace("#8A7E58", "#6b7774")
    raw = raw.replace("#1C1813", "#151a19").replace("#8A8069", "#6b7774").replace("JetBrains Mono, monospace", "Lexend, sans-serif")
    # başlıklardaki "02 " numaralarını kaldır, id ver
    toc = []
    def h2(m):
        inner = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        inner = re.sub(r"^\d{2}\s*", "", inner)
        hid = f"b{len(toc) + 1}"
        toc.append((hid, inner))
        return f'<h2 id="{hid}">{escape(inner)}</h2>'
    raw = re.sub(r"<h2[^>]*>(.*?)</h2>", h2, raw, flags=re.S)
    raw = re.sub(r'<div class="hr"></div>', "", raw)
    toc_html = "".join(f'<a href="#{i}">{escape(t)}</a>' for i, t in toc)
    m = MAKALE
    body = f'''<section class="art-head"><div class="wrap">
  <nav class="crumbs"><a href="{root}index.html">Ana sayfa</a><a href="{root}rehberler.html">Rehberler</a><a href="{root}rehberler.html#ev">Elektrikli araç</a></nav>
  <h1 style="max-width:22ch">{escape(m["baslik"])}</h1>
  <p class="dek" style="max-width:62ch">{escape(m["ozet"])}</p>
  <p class="meta"><span class="by">yenipil yayın kurulu</span><span>{m["tarih_tr"]}</span><span>{m["dk"]} dk okuma</span></p>
</div></section>
<div class="wrap">
  <figure class="art-fig"><img src="{root}assets/img/haber/{m["img"]}.jpg" alt="Elektrikli otomobil batarya paketi"><figcaption>{escape(m["img_not"])}</figcaption></figure>
  <div class="art-wrap">
    <article class="prose">{raw}</article>
    <aside><nav class="toc" aria-label="İçindekiler"><p class="kicker" style="margin-bottom:10px">İçindekiler</p>{toc_html}</nav></aside>
  </div>
</div>'''
    return page(m["baslik"].replace("“", "").replace("”", ""), m["ozet"], body, root=root, active="rehberler", show_trend=False)


# ---------------------------------------------------------------- sözlük
TR_ORDER = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"


def sozluk_page():
    terms = sorted(ESKI["terms"], key=lambda t: [TR_ORDER.find(ch) if ch in TR_ORDER else 99 for ch in t["t"].upper()])
    groups = {}
    for t in terms:
        groups.setdefault(t["t"][0].upper(), []).append(t)
    letters = [l for l in TR_ORDER if l in groups]
    az = "".join(f'<a href="#{l}">{l}</a>' for l in letters)
    blocks = []
    for l in letters:
        items = "".join(f'<div class="term"><h3>{escape(t["t"])}{f"<small>{escape(t["k"])}</small>" if t["k"] else ""}</h3><p>{t["d"]}</p></div>' for t in groups[l])
        blocks.append(f'<h2 class="gloss-letter" id="{l}">{l}</h2><div class="gloss">{items}</div>')
    body = f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs"><a href="index.html">Ana sayfa</a><span>Sözlük</span></nav>
  <h1>Batarya sözlüğü</h1>
  <p>Teknik veri sayfalarında ve haberlerde geçen terimlerin kısa, sade açıklamaları.</p>
  <nav class="az" style="margin-top:22px">{az}</nav>
</div></section>
<section class="section"><div class="wrap">{"".join(blocks)}</div></section>'''
    return page("Batarya sözlüğü", "Ah, kWh, SoH, LFP, NMC, C-oranı, termal kaçış ve diğer batarya terimlerinin açıklamaları.", body, active="sozluk")


# ---------------------------------------------------------------- hakkında
def hakkinda_page(S):
    body = f'''<section class="page-head"><div class="wrap">
  <nav class="crumbs"><a href="index.html">Ana sayfa</a><span>Hakkında</span></nav>
  <h1>Pili anlatan, satmayan bir yayın</h1>
  <p>Yenipil, enerji depolamayı telefondaki hücreden elektrikli aracın paketine kadar sade ve dürüst biçimde anlatmak için var.</p>
</div></section>
<div class="wrap"><div class="art-wrap">
<article class="prose">
<p>Üretici broşürlerindeki parlak rakamların arkasına geçip bir bataryayı gerçekte neyin iyi, neyin kötü yaptığını konuşuyoruz. Bağımsız bir yayınız; hiçbir markadan ücret almadan yazıyoruz.</p>
<h2>Neye inanıyoruz</h2>
<h3>Rakam, iddiadan önce gelir</h3>
<p>Her teknik iddiayı ölçülebilir bir veriye dayandırmaya çalışırız. “Daha iyi” yerine “%X daha fazla” demeyi tercih ederiz.</p>
<h3>Sadelik, basitleştirme değildir</h3>
<p>Karmaşık konuyu anlaşılır anlatırız ama yanlış anlatmayız. Gerektiğinde “kesin cevabı yok” demekten çekinmeyiz.</p>
<h3>Okur, reklam vereni yener</h3>
<p>Bir ürün kötüyse kötü deriz. Bağımsızlığımız tek sermayemiz.</p>
<h2 id="yontem">Veri yöntemi</h2>
<p>Elektrikli araç veritabanımızdaki {len(S):,} aracın teknik verileri <a href="https://ev-database.org" rel="noopener" target="_blank">EV Database</a> (ev-database.org) kaynaklıdır ve Türkçeye uyarlanmıştır. Menzil ve tüketim değerleri, üreticinin beyan ettiği WLTP değerleri değil, gerçek kullanım tahminleridir. Fiyatları bilinçli olarak göstermiyoruz: Türkiye'de fiyatlar sık değişiyor ve teknik karşılaştırmanın önüne geçiyor.</p>
<p>Haberlerde her zaman birincil kaynağın bağlantısını veririz. Fotoğrafların hakları sahiplerine aittir; kaynakları her görselin altında belirtilir.</p>
<h2 id="iletisim">Bir düzeltme, soru ya da öneri mi var?</h2>
<p>Yanlış bir rakam gördüysen bize yaz; kaynaklı her düzeltmeyi ciddiye alır ve yayınlarız. E-posta: <b>iletisim@yenipil.com</b></p>
</article>
<aside><div class="side-box"><h3>Bir dosyayı nasıl hazırlıyoruz?</h3><ol class="rank">
<li>Soruyu ölçülebilir hâle getiririz.</li><li>Birincil kaynağa gideriz: teknik doküman, standart test, hakemli çalışma.</li>
<li>Laboratuvar verisini gerçek kullanımla sınarız.</li><li>Tahminse tahmin olduğunu, aralıksa aralığını yazarız.</li></ol></div></aside>
</div></div>'''.replace(f"{len(S):,}", f"{len(S):,}".replace(",", "."))
    return page("Hakkında", "Yenipil hakkında: yayın ilkeleri, veri yöntemi ve iletişim.", body, active="hakkinda")


def build_all(S, write):
    write("index.html", index_page(S))
    write("haberler.html", haberler_page())
    for h in HABERLER:
        write(f"haber/{h['slug']}.html", haber_page(h))
    write("rehberler.html", rehberler_page())
    write("makale/ev-batarya-omru.html", makale_page())
    write("sozluk.html", sozluk_page())
    write("hakkinda.html", hakkinda_page(S))
