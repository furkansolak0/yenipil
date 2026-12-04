"""Tüm sayfaların ortak iskeleti: <head>, üst bant, alt bilgi."""
from html import escape

SITE = "yenipil"
FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='6' fill='%23151a19'/%3E"
           "%3Crect x='11' y='6' width='10' height='21' rx='2' fill='none' stroke='%23fff' stroke-width='2.4'/%3E"
           "%3Crect x='14' y='3.5' width='4' height='3' fill='%23fff'/%3E"
           "%3Crect x='13.4' y='15' width='5.2' height='9.6' fill='%2300c08b'/%3E%3C/svg%3E")

NAV = [
    ("haberler", "Haberler", "haberler.html"),
    ("rehberler", "Rehberler", "rehberler.html"),
    ("araclar", "Elektrikli Araçlar", "elektrikli-araclar.html"),
]
NAV_SOFT = [
    ("sozluk", "Sözlük", "sozluk.html"),
    ("hakkinda", "Hakkında", "hakkinda.html"),
]

ICON_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M20 20l-4.6-4.6"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'


def logo(root):
    return (f'<a class="logo" href="{root}index.html" aria-label="yenipil ana sayfa">'
            '<span class="l1">yeni</span><span class="l2">pil<i></i></span></a>')


def header(root, active):
    links = []
    for key, label, href in NAV:
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{root}{href}"{cur}>{label}</a>')
    links.append('<span class="sep"></span>')
    for key, label, href in NAV_SOFT:
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'<a class="soft" href="{root}{href}"{cur}>{label}</a>')
    return f'''<header class="top">
  <div class="wrap top__bar">
    {logo(root)}
    <nav class="nav" id="nav" aria-label="Ana menü">{"".join(links)}</nav>
    <div class="top__right">
      <button class="icon-btn" id="searchBtn" aria-label="Ara" aria-expanded="false">{ICON_SEARCH}</button>
      <button class="icon-btn burger" id="menuBtn" aria-label="Menü" aria-expanded="false">{ICON_MENU}</button>
    </div>
  </div>
  <div class="search-pop" id="searchPop">
    <form class="wrap" action="{root}elektrikli-araclar.html" method="get" role="search">
      <input type="search" name="q" placeholder="Araç ara: marka, model…" aria-label="Araç ara">
      <button class="btn btn--accent" type="submit">Ara</button>
    </form>
  </div>
</header>'''


def trend(root):
    items = [
        ("Katı hâl batarya", "haberler.html#kimya"),
        ("LFP ve sodyum-iyon", "haberler.html#kimya"),
        ("Isı pompalı araçlar", "elektrikli-araclar.html?hp=1"),
        ("En uzun menzil", "elektrikli-araclar.html?sort=range"),
        ("Hızlı şarj", "elektrikli-araclar.html?sort=fast"),
        ("Batarya ömrü", "makale/ev-batarya-omru.html"),
        ("Sözlük", "sozluk.html"),
    ]
    a = "".join(f'<a href="{root}{h}">{escape(t)}</a>' for t, h in items)
    return f'<div class="trend"><div class="wrap"><b>Gündem</b>{a}</div></div>'


def footer(root):
    return f'''<footer class="foot">
  <div class="wrap foot__grid">
    <div>
      {logo(root)}
      <p class="foot__about">Pil, batarya ve elektrikli araçlar üzerine Türkçe haber, rehber ve teknik veri. Bağımsız; üreticiler için değil, okurlar için.</p>
      <form class="news-form" onsubmit="event.preventDefault();this.querySelector('button').textContent='Teşekkürler';">
        <input type="email" required placeholder="E-posta adresin" aria-label="E-posta">
        <button class="btn btn--accent" type="submit">Abone ol</button>
      </form>
    </div>
    <div><h4>Bölümler</h4><ul>
      <li><a href="{root}haberler.html">Haberler</a></li>
      <li><a href="{root}rehberler.html">Rehberler</a></li>
      <li><a href="{root}elektrikli-araclar.html">Elektrikli Araçlar</a></li>
      <li><a href="{root}sozluk.html">Sözlük</a></li></ul></div>
    <div><h4>Veritabanı</h4><ul>
      <li><a href="{root}elektrikli-araclar.html?status=current">Satıştaki araçlar</a></li>
      <li><a href="{root}elektrikli-araclar.html?sort=range">En uzun menzil</a></li>
      <li><a href="{root}elektrikli-araclar.html?sort=eff">En verimli</a></li>
      <li><a href="{root}elektrikli-araclar.html?hp=1">Isı pompalılar</a></li></ul></div>
    <div><h4>Yenipil</h4><ul>
      <li><a href="{root}hakkinda.html">Hakkında</a></li>
      <li><a href="{root}hakkinda.html#yontem">Veri yöntemi</a></li>
      <li><a href="{root}hakkinda.html#iletisim">İletişim</a></li></ul></div>
  </div>
  <div class="wrap foot__bottom"><span>© 2026 yenipil.com</span><span>Araç teknik verileri: EV Database (ev-database.org) · Fotoğrafların hakları sahiplerine aittir.</span></div>
</footer>'''


def page(title, desc, body, root="", active=None, head_extra="", scripts="", show_trend=True, full_title=False):
    t = title if full_title else f"{title} — {SITE}"
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(t)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="icon" href="{FAVICON}">
{FONT}
<link rel="stylesheet" href="{root}assets/css/style.css">
{head_extra}
</head>
<body>
{header(root, active)}
{trend(root) if show_trend else ""}
<main>
{body}
</main>
{footer(root)}
<script src="{root}assets/js/main.js"></script>
{scripts}
</body>
</html>
'''
