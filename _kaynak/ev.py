"""Elektrikli araç verisini Türkçeleştirir; liste verisini (evs.js) ve araç sayfalarını üretir."""
import json, os, re
from html import escape
from sablon import page
from aile import aile
from urllib.parse import quote

AY = {"January": "Ocak", "February": "Şubat", "March": "Mart", "April": "Nisan", "May": "Mayıs",
      "June": "Haziran", "July": "Temmuz", "August": "Ağustos", "September": "Eylül",
      "October": "Ekim", "November": "Kasım", "December": "Aralık"}
AY3 = {k[:3]: v for k, v in AY.items()}
ULKE = {"United Kingdom": "Birleşik Krallık", "The Netherlands": "Hollanda", "Germany": "Almanya"}

def tr_months(s):
    s = re.sub(r"\b(" + "|".join(AY) + r")\b", lambda m: AY[m.group(1)], s)
    s = re.sub(r"\b(" + "|".join(AY3) + r")\b(?= \d{4})", lambda m: AY3[m.group(1)], s)
    return s

def avail_tr(a):
    a = a or ""
    m = re.match(r"Discontinued \((.+) - (.+)\)", a)
    if m:
        return f"Üretimden kalktı ({tr_months(m.group(1))} – {tr_months(m.group(2))})"
    m = re.match(r"Available to order since (.+)", a)
    if m:
        return f"{tr_months(m.group(1))} ayından beri satışta"
    m = re.match(r"Available to order from (.+?)\*?$", a)
    if m:
        return f"{tr_months(m.group(1))} itibarıyla sipariş verilebilir"
    return tr_months(a)

def country_avail_tr(t):
    if t == "Not Available":
        return "Satılmıyor"
    m = re.match(r"Since (.+)", t)
    if m:
        return f"{tr_months(m.group(1))} ayından beri"
    m = re.match(r"Expected (.+)", t)
    if m:
        return f"Bekleniyor: {tr_months(m.group(1))}"
    return tr_months(t).replace(" - ", " – ")

# ---------------- etiket sözlüğü ----------------
LAB = {
    "City - Cold Weather": "Şehir içi · soğuk hava", "Highway - Cold Weather": "Otoyol · soğuk hava",
    "Combined - Cold Weather": "Karma · soğuk hava", "City - Mild Weather": "Şehir içi · ılıman hava",
    "Highway - Mild Weather": "Otoyol · ılıman hava", "Combined - Mild Weather": "Karma · ılıman hava",
    "First Leg Distance": "1. etap mesafesi", "Charging Stop": "Şarj molası", "Second Leg Distance": "2. etap mesafesi",
    "Total Distance": "Toplam mesafe", "First Leg Duration": "1. etap süresi", "Second Leg Duration": "2. etap süresi",
    "Total Duration": "Toplam süre",
    "Nominal Capacity": "Nominal kapasite", "Battery Type": "Batarya tipi", "Number of Cells": "Hücre sayısı",
    "Architecture": "Mimari", "Warranty Period": "Garanti süresi", "Warranty Mileage": "Garanti mesafesi",
    "Useable Capacity": "Kullanılabilir kapasite", "Cathode Material": "Katot malzemesi",
    "Pack Configuration": "Paket yapısı", "Nominal Voltage": "Nominal gerilim", "Form Factor": "Hücre formu",
    "Name / Reference": "Hücre adı / referans",
    "Charge Port": "Şarj soketi", "Port Location": "Soket konumu", "Port Location 2": "2. soket konumu",
    "Charge Power": "Şarj gücü", "Charge Speed": "Şarj hızı", "Charge Power (max)": "Şarj gücü (maks.)",
    "Charge Power (10-80%)": "Şarj gücü (%10–80 ort.)", "Autocharge Supported": "Autocharge desteği",
    "Plug & Charge Supported": "Plug & Charge desteği", "Supported Protocol": "Desteklenen protokol",
    "Preconditioning Possible": "Batarya ön koşullandırma", "Automatically using Navigation": "Navigasyonla otomatik",
    "Acceleration 0 - 100 km/h": "0–100 km/sa hızlanma", "Top Speed": "Azami hız", "Electric Range": "Elektrikli menzil",
    "Total Power": "Toplam güç", "Total Torque": "Toplam tork", "Drive": "Çekiş",
    "V2L Supported": "V2L desteği", "Max. Output Power": "Maks. çıkış gücü", "Exterior Outlet(s)": "Dış priz(ler)",
    "Interior Outlet(s)": "İç priz(ler)", "V2H via AC Supported": "AC üzerinden V2H", "V2H via DC Supported": "DC üzerinden V2H",
    "V2G via AC Supported": "AC üzerinden V2G", "V2G via DC Supported": "DC üzerinden V2G",
    "Range": "Menzil", "Vehicle Consumption": "Araç tüketimi", "CO2 Emissions": "CO₂ salımı",
    "Vehicle Fuel Equivalent": "Yakıt eşdeğeri (araç)", "Rated Consumption": "Beyan edilen tüketim",
    "Rated Fuel Equivalent": "Yakıt eşdeğeri (beyan)",
    "Safety Rating": "Yıldız", "Adult Occupant": "Yetişkin yolcu", "Child Occupant": "Çocuk yolcu",
    "Rating Year": "Test yılı", "Vulnerable Road Users": "Savunmasız yol kullanıcıları",
    "Safety Assist": "Güvenlik destek sistemleri", "Crash Avoidance": "Çarpışmadan kaçınma",
    "Crash Protection": "Çarpışma koruması", "Post-Crash Safety": "Çarpışma sonrası güvenlik", "Safe Driving": "Güvenli sürüş",
    "Length": "Uzunluk", "Width": "Genişlik", "Width with mirrors": "Aynalarla genişlik", "Height": "Yükseklik",
    "Wheelbase": "Dingil mesafesi", "Weight Unladen (EU)": "Boş ağırlık (AB)", "Gross Vehicle Weight (GVWR)": "Azami yüklü ağırlık",
    "Max. Payload": "Taşıma kapasitesi", "Cargo Volume": "Bagaj hacmi", "Cargo Volume Max": "Bagaj hacmi (koltuklar yatık)",
    "Cargo Volume Frunk": "Ön bagaj (frunk)", "Roof Load": "Tavan yükü", "Tow Hitch Possible": "Çeki demiri",
    "Towing Weight Unbraked": "Çekme kapasitesi (frensiz)", "Towing Weight Braked": "Çekme kapasitesi (frenli)",
    "Vertical Load Max": "Maks. dikey yük", "Weight Measured": "Ölçülen ağırlık", "Weight Front Axle": "Ön aks ağırlığı",
    "Weight Rear Axle": "Arka aks ağırlığı", "Weight Distribution (F/R)": "Ağırlık dağılımı (ön/arka)",
    "Seats": "Koltuk sayısı", "Isofix": "Isofix", "Turning Circle": "Dönüş çapı", "Platform": "Platform",
    "EV Dedicated Platform": "EV'ye özel platform", "Car Body": "Kasa tipi", "Segment": "Segment",
    "Roof Rails": "Tavan rayı", "Heat pump (HP)": "Isı pompası", "HP Standard Equipment": "Isı pompası standart mı?",
}
GRP = {
    "Home / Destination": "Ev / hedef şarjı (AC)", "Fast Charging": "Hızlı şarj (DC)", "Plug & Charge": "Plug & Charge",
    "Battery Preconditioning": "Batarya ön koşullandırma", "Vehicle-to-Load (V2L)": "Araçtan cihaza (V2L)",
    "Vehicle-to-Home (V2H)": "Araçtan eve (V2H)", "Vehicle-to-Grid (V2G)": "Araçtan şebekeye (V2G)",
    "EVDB Real Range": "Gerçek kullanım (EVDB tahmini)", "WLTP Ratings (TEL)": "WLTP · TEL (en hafif donanım)",
    "WLTP Ratings (TEH)": "WLTP · TEH (en ağır donanım)", "WLTP Ratings": "WLTP", "NEDC Ratings": "NEDC",
    "Weight Test (by Bjørn Nyland )": "Tartım testi (Bjørn Nyland)", "Cargo Volume Test (by Bjørn Nyland )": "Bagaj testi (Bjørn Nyland)",
}
VAL = {
    "Yes": "Evet", "No": "Hayır", "No Data": "Veri yok", "Announced": "Duyuruldu", "Limited": "Sınırlı",
    "Varies by country": "Ülkeye göre değişir", "No, optional": "Hayır, opsiyonel", "N/A": "—", "-": "—",
    "Lithium-ion": "Lityum-iyon", "AWD": "Dört çeker (AWD)", "Front": "Önden çekiş (FWD)", "Rear": "Arkadan itiş (RWD)",
    "Hatchback": "Hatchback", "SUV": "SUV", "Sedan": "Sedan", "Liftback Sedan": "Liftback sedan", "Station/Estate": "Station wagon",
    "Small Passenger Van": "Küçük yolcu vanı", "Cabriolet": "Cabrio", "Coupe": "Coupé", "MPV": "MPV",
    "Cylindrical": "Silindirik", "Pouch": "Torba (pouch)", "Prismatic": "Prizmatik", "Supercharger": "Tesla Supercharger",
    "LFP & NMC": "LFP + NMC",
}
SEG = {"Mini": "Mini", "Compact": "Küçük", "Medium": "Orta", "Large": "Büyük", "Executive": "Üst orta",
       "Luxury": "Lüks", "Sports": "Spor", "Passenger Van": "Yolcu vanı"}
SIDE = {"Left Side": "Sol yan", "Right Side": "Sağ yan", "Front Side": "Ön", "Rear Side": "Arka",
        "Driver's Side": "Sürücü tarafı", "Passenger Side": "Yolcu tarafı", "Front": "ön", "Rear": "arka",
        "Middle": "orta", "Left": "sol", "Right": "sağ"}
SEG_SHORT = {"A": "Mini (A)", "B": "Küçük (B)", "C": "Orta (C)", "D": "Büyük (D)", "E": "Üst orta (E)",
             "F": "Lüks (F)", "N": "Ticari / van (N)", "S": "Spor (S)"}
BODY = {"SUV": "SUV", "Hatchback": "Hatchback", "SPV": "Van / MPV", "Sedan": "Sedan", "Liftback": "Liftback",
        "Station": "Station wagon", "Cabrio": "Cabrio", "MPV": "MPV", "Coupe": "Coupé"}

def tr_num(s):
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "\x00", s)     # binlik ayırıcıyı koru
    s = re.sub(r"(?<=\d)\.(?=\d)", ",", s)            # ondalık
    return s.replace("\x00", ".")

def tr_val(k, v):
    if k in ("Platform", "Name / Reference"):
        return v
    if v in VAL:
        return VAL[v]
    if k == "Segment":
        m = re.match(r"([A-Z]+) - (.+)", v)
        if m:
            name = SEG.get(m.group(2), m.group(2))
            return f"{m.group(1)} · {name}" + (" (SUV)" if m.group(1).startswith("J") else "")
    if k.startswith("Port Location"):
        m = re.match(r"(.+?) - (.+)", v)
        if m:
            return f"{SIDE.get(m.group(1), m.group(1))} · {SIDE.get(m.group(2), m.group(2))}"
    v = re.sub(r"^Yes, (\d+) seats?$", r"Evet, \1 koltuk", v)
    v = re.sub(r"(\d+) people$", r"\1 kişi", v)
    v = re.sub(r"(\d+) years$", r"\1 yıl", v)
    v = re.sub(r"(\d+) hours$", r"\1 saat", v)
    v = re.sub(r"(\d+)h ?(\d+)m(in)?$", r"\1 sa \2 dk", v)
    v = re.sub(r"(\d+) ?min$", r"\1 dk", v)
    v = re.sub(r"(\d+(\.\d+)?) sec$", r"\1 sn", v)
    v = v.replace("km/h", "km/sa").replace("l/100km", "l/100 km").replace("Banana Boxes", "muz kutusu")
    v = v.replace("(Adapter)", "(adaptör)").replace("Standard Socket", "standart priz")
    v = re.sub(r"^(\d+)km$", r"\1 km", v)
    return tr_num(v)

def val_class(v):
    return {"Evet": "yes", "Hayır": "no", "Veri yok": "na", "—": "na", "Duyuruldu": "soon",
            "Sınırlı": "soon", "Hayır, opsiyonel": "soon", "Ülkeye göre değişir": "soon"}.get(v, "")

def clean_label(k):
    k = re.sub(r"\s*[*‡]$", "", k).strip()
    m = re.match(r"Charge Time \(0->(\d+) km\)", k)
    if m:
        return f"Şarj süresi (0→{m.group(1)} km)"
    return LAB.get(k, k)

def cp_label(s):
    s = s.replace("Wall Plug", "Ev prizi").replace("-phase", " faz").replace("Shared", "paylaşımlı")
    s = s.replace("1 faz", "Tek faz").replace("3 faz", "Üç faz")
    return tr_num(s)

HEAD = {"Charging Point": "Şarj noktası", "Max. Power": "Maks. güç", "Avg. Power": "Ort. güç", "Power": "Güç",
        "Time": "Süre", "Rate": "Hız", "Charge From": "Başlangıç", "Charge To": "Bitiş"}

def obc_label(h):
    h = h.replace("*", "").strip()
    h = re.sub(r"Standard ([\d.]+) ?kW On-Board Charger", r"Standart \1 kW dahili şarj ünitesi", h)
    h = re.sub(r"Optional ([\d.]+) ?kW On-Board Charger", r"Opsiyonel \1 kW dahili şarj ünitesi", h)
    return tr_num(h)

# ---------------- veri ----------------
def load(veri_dir):
    L = json.load(open(os.path.join(veri_dir, "list.json"), encoding="utf-8"))
    D = json.load(open(os.path.join(veri_dir, "detail.json"), encoding="utf-8"))
    return L, {int(k): v for k, v in D.items()}

def fname(c):
    return f"{c['id']}-{c['slug'].lower()}.html"

def find(detail, sec_id, label, group=None):
    for s in detail.get("sections", []):
        if s["id"] != sec_id:
            continue
        for g in s["groups"]:
            if group is not None and g["name"] != group:
                continue
            for k, v in g["rows"]:
                if re.sub(r"\s*[*‡]$", "", k) == label:
                    return v
    return None

def num(s):
    if not s:
        return None
    m = re.search(r"[\d.,]+", s)
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", ""))
    except ValueError:
        return None

def hp_state(c, d):
    v = find(d, "misc", "Heat pump (HP)") if d else None
    std = find(d, "misc", "HP Standard Equipment") if d else None
    if v == "Yes":
        return "s" if std == "Yes" else ("o" if std == "No, optional" else "v" if std == "Varies by country" else "y")
    if v == "No":
        return "n"
    if v == "Varies by country":
        return "v"
    return "y" if c.get("heatPump") else "?"

HP_TXT = {"s": "Isı pompası standart", "o": "Isı pompası opsiyonel", "v": "Isı pompası ülkeye göre",
          "y": "Isı pompası var", "n": "Isı pompası yok", "?": "Isı pompası bilinmiyor"}

def summary(c, d):
    power = num(find(d, "performance", "Total Power")) if d else None
    ps = None
    if d:
        tp = find(d, "performance", "Total Power") or ""
        m = re.search(r"\((\d+) PS\)", tp)
        ps = int(m.group(1)) if m else None
    top = num(find(d, "performance", "Top Speed")) if d else None
    usable = num(find(d, "battery", "Useable Capacity")) if d else None
    return {
        "i": c["id"], "b": c["brand"], "fa": aile(c["brand"], c["model"]), "m": c["model"], "v": c["variant"],
        "s": {"current": "c", "archive": "a", "upcoming": "u"}[c["status"]],
        "a": avail_tr(c["availability"]), "u": fname(c),
        "d": c["drive"], "sg": c["segment"], "bd": c["body"], "se": c["seats"],
        "hp": hp_state(c, d), "st": c["stars"],
        "v2l": int(bool(c["v2l"])), "v2h": int(bool(c["v2h"])), "v2g": int(bool(c["v2g"])),
        "r": c["range"], "e": c["eff"], "w": c["weight"], "ac": c["accel"], "o": c["oneStop"],
        "bt": usable or c["battery"], "f": c["fastcharge"], "t": c["towing"], "c": c["cargo"],
        "y": c["yearFrom"], "y2": c["yearTo"], "df": c["dateFrom"], "ch": c["chem"], "pl": c["plug"],
        "kw": int(power) if power else None, "ps": ps, "ts": int(top) if top else None,
    }

# ---------------- sayfa parçaları ----------------
def fmt(n, dec=0):
    if n is None:
        return "—"
    s = f"{n:,.{dec}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")
    return s

def badges(s, dark=False):
    out = []
    drive = {"AWD": "Dört çeker", "FWD": "Önden çekiş", "RWD": "Arkadan itiş"}[s["d"]]
    out.append(f'<span class="badge">{drive}</span>')
    if s["bd"]:
        out.append(f'<span class="badge">{BODY.get(s["bd"], s["bd"])}</span>')
    if s["sg"]:
        out.append(f'<span class="badge">Segment {SEG_SHORT.get(s["sg"], s["sg"])}</span>')
    if s["se"]:
        out.append(f'<span class="badge">{s["se"]} koltuk</span>')
    cls = "hp" if s["hp"] in "soyv" else ("no" if s["hp"] == "n" else "")
    out.append(f'<span class="badge {cls}">{HP_TXT[s["hp"]]}</span>')
    if s["ch"]:
        out.append(f'<span class="badge">{s["ch"].replace("LFPNCM", "LFP+NMC")}</span>')
    for k, lab in (("v2l", "V2L"), ("v2h", "V2H"), ("v2g", "V2G")):
        if s[k]:
            out.append(f'<span class="badge hp">{lab}</span>')
    return '<div class="badges">' + "".join(out) + "</div>"

def kv_table(rows):
    trs = []
    for k, v in rows:
        lab = clean_label(k)
        val = tr_val(re.sub(r"\s*[*‡]$", "", k), v) if v != "" else "—"
        cls = val_class(val)
        trs.append(f'<tr><td>{escape(lab)}</td><td class="{cls}">{escape(val)}</td></tr>')
    return '<table class="kv">' + "".join(trs) + "</table>"

def two_cols(rows):
    if len(rows) < 4:
        return kv_table(rows)
    h = (len(rows) + 1) // 2
    return f'<div class="cols">{kv_table(rows[:h])}{kv_table(rows[h:])}</div>'

def bars(rows, unit, cold_first=True):
    vals = [(clean_label(k), num(v)) for k, v in rows]
    mx = max((v for _, v in vals if v), default=1)
    out = []
    for lab, v in vals:
        cold = "soğuk" in lab
        w = 0 if not v else round(v / mx * 100, 1)
        out.append(f'<div class="bar"><span>{escape(lab)}</span><div class="bar__track"><div class="bar__fill{" cold" if cold else ""}" style="width:{w}%"></div></div><b>{fmt(v)} {unit}</b></div>')
    return '<div class="bars">' + "".join(out) + "</div>"

SEC_ORDER = [
    ("range", "menzil", "Gerçek menzil", "Menzil"),
    ("longdistance", "uzun-yol", "Uzun yol uygunluğu", "Uzun yol"),
    ("battery", "batarya", "Batarya", "Batarya"),
    ("charging", "sarj", "Şarj", "Şarj"),
    ("performance", "performans", "Performans", "Performans"),
    ("v2x", "v2x", "Çift yönlü şarj (V2X)", "V2X"),
    ("efficiency", "tuketim", "Enerji tüketimi", "Tüketim"),
    ("real-consumption", "gercek-tuketim", "Gerçek enerji tüketimi", None),
    ("safety", "guvenlik", "Güvenlik (Euro NCAP)", "Güvenlik"),
    ("dimensions", "boyutlar", "Boyutlar ve ağırlık", "Boyutlar"),
    ("misc", "diger", "Diğer özellikler", "Diğer"),
]
NOTES = {
    "range": "Gerçek menzil tahmini; hız, sıcaklık ve klima kullanımına göre değişir. Soğuk hava: −10 °C ve klima açık; ılıman hava: 23 °C ve klima kapalı.",
    "longdistance": "Uzun yol puanı, aracın %80'e kadar 15 dakikalık tek bir şarj molasıyla otoyolda gidebildiği toplam mesafeye (1 durak menzil) göre verilir.",
    "real-consumption": "Batarya şarj kayıpları dahil, araç tarafından harcanan enerji tahmini.",
}

def stars_html(n, total=5):
    if n is None:
        return '<span class="na">—</span>'
    full = max(0, min(total, int(round(n))))
    return f'<span class="stars-row" title="{fmt(n, 1)} / {total}">{"★" * full}<span class="off">{"★" * (total - full)}</span></span>'

def section_html(sec, s):
    sid = sec["id"]
    meta = next((x for x in SEC_ORDER if x[0] == sid), None)
    if not meta:
        return ""
    _, anchor, title, _ = meta
    sub = sec.get("sub") or ""
    m = re.match(r"between ([\d,]+) - ([\d,]+) (.+)", sub)
    if m:
        sub = f"{tr_num(m.group(1))} – {tr_num(m.group(2))} {m.group(3)} arası"
    if sid == "longdistance" and sub:
        sub = f"{tr_num(sub)}"
    inner = []
    if sid in ("range", "real-consumption"):
        rows = [r for g in sec["groups"] for r in g["rows"]]
        order = [r for r in rows if "Mild" in r[0]] + [r for r in rows if "Cold" in r[0]]
        inner.append(bars(order, "km" if sid == "range" else "Wh/km"))
    elif sid == "safety":
        rows = [r for g in sec["groups"] for r in g["rows"] if not r[0].startswith("Safety Rating")]
        st = s["st"]
        head = f'<p style="margin-top:8px">{stars_html(st) if st is not None else "Euro NCAP yıldızı açıklanmadı"}</p>' if st is not None else ""
        inner.append(head + two_cols(rows))
    else:
        for g in sec["groups"]:
            if g["name"]:
                inner.append(f'<h3>{escape(GRP.get(g["name"], g["name"]))}</h3>')
            inner.append(two_cols(g["rows"]) if not g["name"] else kv_table(g["rows"]) if len(g["rows"]) < 5 else two_cols(g["rows"]))
    if sid in NOTES:
        inner.append(f'<p class="note">{NOTES[sid]}</p>')
    sub_html = f"<span>{escape(sub)}</span>" if sub else ""
    if sid == "longdistance" and sec.get("sub"):
        try:
            val = float(sec["sub"].split("/")[0])
            sub_html = f'<span>{stars_html(val)} &nbsp;{tr_num(sec["sub"])}</span>'
        except ValueError:
            pass
    return f'<section class="sheet" id="{anchor}"><h2>{title}{sub_html}</h2>{"".join(inner)}</section>'

def charge_html(d):
    out = []
    ct = d.get("charge", {}).get("charge-table")
    if ct and ct["tables"]:
        parts = []
        for t in ct["tables"]:
            base = [HEAD.get(h, h) for h in t["head"] if "On-Board" not in h]
            obc = [obc_label(h) for h in t["head"] if "On-Board" in h]
            rows = t["rows"]
            n = len(obc) or 1
            per = max(1, len(rows) // n)
            for i in range(n):
                chunk = rows[i * per:(i + 1) * per]
                cap = f"<caption>{escape(obc[i])}</caption>" if obc else ""
                th = "".join(f"<th>{escape(h)}</th>" for h in base)
                trs = "".join("<tr>" + "".join(f"<td>{escape(cp_label(c) if j == 0 else tr_val('', c))}</td>" for j, c in enumerate(r)) + "</tr>" for r in chunk)
                parts.append(f'<div class="ctable-wrap"><table class="ctable">{cap}<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
        out.append(f'<section class="sheet" id="ev-sarji"><h2>Ev ve hedef şarjı <span>%0 → %100</span></h2>{"".join(parts)}'
                   '<p class="note">† Güç, aracın dahili şarj ünitesi tarafından sınırlanır. Süreler tamamen boş bataryadan tam dolu bataryaya kadardır.</p></section>')
    ft = d.get("charge", {}).get("fastcharge-table")
    if ft and ft["tables"]:
        parts = []
        for idx, t in enumerate(ft["tables"]):
            base = [HEAD.get(h, h) for h in t["head"]]
            th = "".join(f"<th>{escape(h)}</th>" for h in base)
            trs = "".join("<tr>" + "".join(f"<td>{escape(cp_label(c) if j == 0 else tr_val('', c))}</td>" for j, c in enumerate(r)) + "</tr>" for r in t["rows"])
            cap = "<caption>Üreticinin açıkladığı değer</caption>" if "Charge From" in t["head"] else ""
            parts.append(f'<div class="ctable-wrap"><table class="ctable">{cap}<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
        out.append(f'<section class="sheet" id="hizli-sarj"><h2>Hızlı şarj <span>%10 → %80</span></h2>{"".join(parts)}'
                   '<p class="note">Hızlı şarjda güç %80\'den sonra belirgin biçimde düşer; bu yüzden tipik bir mola %10–80 arasıdır. † Değer aracın kabul edebildiği güçle sınırlıdır.</p></section>')
    return "".join(out)

def avail_html(d):
    if not d.get("availability"):
        return ""
    trs = "".join(f'<tr><td>{ULKE.get(k, k)}</td><td>{escape(country_avail_tr(v))}</td></tr>' for k, v in d["availability"])
    return (f'<section class="sheet" id="satis"><h2>Satış durumu</h2><table class="kv">{trs}</table>'
            '<p class="note">Türkiye satış durumu ve fiyatları için distribütörün güncel listesine bakın.</p></section>')

def key_strip(s, d):
    usable = s["bt"]
    items = [
        ("Gerçek menzil", fmt(s["r"]), "km"),
        ("Kullanılabilir batarya", fmt(usable, 1) if usable and usable % 1 else fmt(usable), "kWh"),
        ("Verimlilik", fmt(s["e"]), "Wh/km"),
        ("Hızlı şarj (ort.)", fmt(s["f"]) if s["f"] else "—", "kW" if s["f"] else ""),
        ("0–100 km/sa", fmt(s["ac"], 1), "sn"),
        ("Güç", fmt(s["kw"]) if s["kw"] else "—", f"kW · {s['ps']} PS" if s["ps"] else ("kW" if s["kw"] else "")),
    ]
    return '<dl class="keys">' + "".join(f"<div><dt>{a}</dt><dd>{b}<small>{c}</small></dd></div>" for a, b, c in items) + "</dl>"

def car_page(c, d, s, siblings, root="../"):
    name = f'{c["brand"]} {c["model"]}'
    var = f'<small>{escape(c["variant"])}</small>' if c["variant"] else ""
    st_cls = {"c": "current", "a": "archive", "u": "upcoming"}[s["s"]]
    secs_by_id = {x["id"]: x for x in (d or {}).get("sections", [])}
    nav, body = [], []
    for sid, anchor, title, short in SEC_ORDER:
        if sid in secs_by_id:
            body.append(section_html(secs_by_id[sid], s))
            if short:
                nav.append(f'<a href="#{anchor}">{short}</a>')
    if d:
        ch = charge_html(d)
        if ch:
            body.append(ch)
            nav.append('<a href="#ev-sarji">Ev şarjı</a><a href="#hizli-sarj">Hızlı şarj</a>')
        av = avail_html(d)
        if av:
            body.append(av)
            nav.append('<a href="#satis">Satış</a>')
    else:
        body.append('<section class="sheet"><h2>Teknik veriler</h2><p style="margin-top:10px">Bu aracın ayrıntılı teknik sayfası hazırlanıyor. Özet değerler yukarıda.</p></section>')
    sib = "".join(
        f'<a class="mini-car" href="{x["u"]}"><img src="{root}assets/img/ev/{x["i"]}-k.jpg" alt="" loading="lazy" onerror="this.style.visibility=&quot;hidden&quot;"><div><b>{escape(x["b"])} {escape(x["m"])}</b><span>{fmt(x["r"])} km · {fmt(x["bt"], 1) if x["bt"] and x["bt"] % 1 else fmt(x["bt"])} kWh</span></div></a>'
        for x in siblings)
    side = f'''<aside><div class="side-sticky">
  <div class="side-box"><h3>{escape(c["brand"])} modelleri</h3>{sib or "<p>Başka model yok.</p>"}
  <a class="more" href="{root}elektrikli-araclar.html?marka={quote(c["brand"])}" style="display:block;margin-top:12px">Tüm {escape(c["brand"])} araçları →</a></div>
  <div class="side-box"><h3>Bu sayfa hakkında</h3><p style="font-size:14px;color:var(--text-2)">Teknik veriler EV Database (ev-database.org) kaynaklıdır ve Türkçeye uyarlanmıştır. Fiyatlar gösterilmez; donanım ve pazar farklılıkları olabilir.</p></div>
</div></aside>'''
    head = f'''<section class="car-head"><div class="wrap">
  <nav class="crumbs"><a href="{root}index.html">Ana sayfa</a><a href="{root}elektrikli-araclar.html">Elektrikli araçlar</a><a href="{root}elektrikli-araclar.html?marka={quote(c["brand"])}">{escape(c["brand"])}</a><a href="{root}elektrikli-araclar.html?marka={quote(c["brand"])}&amp;model={quote(s["fa"])}">{escape(s["fa"])}</a></nav>
  <div class="car-head__grid">
    <div>
      <h1>{escape(name)}{var}</h1>
      <p class="avail {st_cls}">{escape(s["a"])}</p>
      {badges(s)}
      {key_strip(s, d)}
    </div>
    <div class="car-head__img"><img src="{root}assets/img/ev/{c["id"]}.jpg" alt="{escape(name)}" width="768" height="432" onerror="this.remove()"></div>
  </div>
</div></section>
<nav class="car-nav" aria-label="Bölümler"><div class="wrap">{"".join(nav)}</div></nav>
<div class="wrap car-body"><div>{"".join(body)}</div>{side}</div>'''
    desc = f'{name}: gerçek menzil {fmt(s["r"])} km, {fmt(s["bt"])} kWh batarya, {fmt(s["e"])} Wh/km tüketim, hızlı şarj, ısı pompası, boyutlar ve tüm teknik özellikler.'
    title = f'{name} {c["variant"] and "(" + c["variant"] + ") "}teknik özellikler, menzil ve şarj'
    return page(title, desc, head, root=root, active="araclar", show_trend=False)

def build(project, veri_dir):
    L, D = load(veri_dir)
    S = [summary(c, D.get(c["id"])) for c in L]
    by_id = {s["i"]: s for s in S}
    out_dir = os.path.join(project, "arac")
    os.makedirs(out_dir, exist_ok=True)
    keep = set()
    by_brand = {}
    for s in S:
        by_brand.setdefault(s["b"], []).append(s)
    for c in L:
        s = by_id[c["id"]]
        sib = sorted([x for x in by_brand[c["brand"]] if x["i"] != c["id"]],
                     key=lambda x: (x["s"] != "c", -(x["df"] or 0)))[:8]
        f = fname(c)
        keep.add(f)
        with open(os.path.join(out_dir, f), "w", encoding="utf-8") as fh:
            fh.write(car_page(c, D.get(c["id"]), s, sib))
    for f in os.listdir(out_dir):
        if f.endswith(".html") and f not in keep:
            os.remove(os.path.join(out_dir, f))
    data_dir = os.path.join(project, "assets", "data")
    os.makedirs(data_dir, exist_ok=True)
    with open(os.path.join(data_dir, "evs.js"), "w", encoding="utf-8") as fh:
        fh.write("window.EVS=" + json.dumps(S, ensure_ascii=False, separators=(",", ":")) + ";")
    return S, D
