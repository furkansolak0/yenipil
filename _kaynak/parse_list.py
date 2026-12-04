"""ev-database ana sayfasındaki tüm araç kartlarını özet JSON'a çevirir."""
import json, re, sys
from bs4 import BeautifulSoup

src, out = sys.argv[1], sys.argv[2]
soup = BeautifulSoup(open(src, encoding="utf-8").read(), "lxml")

def txt(el):
    return el.get_text(" ", strip=True) if el else None

def num(item, cls):
    el = item.select_one("span." + cls)
    if not el:
        return None
    t = el.get_text(strip=True).replace(",", "")
    try:
        return float(t) if "." in t else int(t)
    except ValueError:
        return None

cars = []
for it in soup.select("div.list-item"):
    a = it.select_one("a.title")
    if not a:
        continue
    href = a["href"]
    cid = int(re.search(r"/car/(\d+)/", href).group(1))
    spans = a.find_all("span", recursive=False)
    brand = spans[0].get_text(strip=True)
    model_el = a.select_one("span.model")
    my = model_el.find("span")
    variant = my.get_text(strip=True).strip("()") if my else ""
    if my:
        my.extract()
    model = model_el.get_text(" ", strip=True)

    avail = it.select_one("div.availability")
    status = [c for c in avail.get("class", []) if c != "availability"][0]

    row1 = it.select_one(".icons-row-1")
    drive_tip = row1.find("span", attrs={"data-tooltip": True})["data-tooltip"]
    drive = {"Front Wheel Drive": "FWD", "Rear Wheel Drive": "RWD", "All Wheel Drive": "AWD"}[drive_tip]
    seg = row1.select_one("[class^=size-]")
    seats_el = row1.select_one("[class*=seats-]")
    seats = int(re.search(r"seats-(\d+)", " ".join(seats_el["class"])).group(1)) if seats_el else None
    hp = bool(it.select_one('[data-tooltip="Heat pump available"]'))

    def tip_possible(prefix):
        el = it.find(attrs={"data-tooltip": re.compile("^" + prefix)})
        return bool(el) and "not possible" not in el["data-tooltip"]

    stars = None
    st = it.select_one("span.safety")
    if st and st.get_text(strip=True).isdigit():
        stars = int(st.get_text(strip=True))

    hidden = it.select_one("div.hidden")
    shape = hidden.select_one("[class^=shape-]")
    chem = [c for el in hidden.select("[class^=battchem_]") for c in el["class"] if c.startswith("battchem_")]
    plug = hidden.select_one("[class^=plug-]")
    img = it.select_one(".img img")

    cars.append({
        "id": cid,
        "slug": href.rstrip("/").split("/")[-1],
        "brand": brand,
        "model": model,
        "variant": variant,
        "status": status,                       # current / upcoming / archive
        "availability": txt(avail),
        "img": img["src"] if img else None,
        "drive": drive,
        "segment": txt(seg),
        "seats": seats,
        "heatPump": hp,
        "towbar": bool(it.select_one("span.tow-hitch")),
        "stars": stars,
        "v2l": tip_possible("Vehicle-2-Load"),
        "v2h": tip_possible("Vehicle-2-Home"),
        "v2g": tip_possible("Vehicle-2-Grid"),
        "range": num(it, "erange_real") if False else int(re.sub(r"\D", "", txt(it.select_one(".erange_real")) or "0") or 0) or None,
        "eff": int(re.sub(r"\D", "", txt(it.select_one(".efficiency")) or "0") or 0) or None,
        "weight": num(it, "weight"),
        "accel": num(it, "acceleration"),
        "oneStop": num(it, "long_distance_total_sort"),
        "battery": num(it, "battery"),
        "fastcharge": num(it, "fastcharge_speed"),
        "towing": num(it, "towweight"),
        "cargo": num(it, "cargosort"),
        "yearFrom": num(hidden, "year_from"),
        "yearTo": num(hidden, "year_to"),
        "dateFrom": num(hidden, "date_from"),
        "rank": num(hidden, "rank"),
        "body": shape.get_text(strip=True) if shape else None,
        "chem": chem[0].replace("battchem_", "").upper() if chem else None,
        "plug": plug.get_text(strip=True) if plug else None,
    })

json.dump(cars, open(out, "w", encoding="utf-8"), ensure_ascii=False)
from collections import Counter
print(len(cars), "araç")
print(Counter(c["status"] for c in cars))
print(Counter(c["brand"] for c in cars).most_common(12))
print(cars[0])
