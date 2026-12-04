"""ev-database araç detay sayfalarını yapılandırılmış JSON'a çevirir.
Kullanım: python3 -I parse_detail.py <cars_dir> <out.json>"""
import json, os, re, sys
from bs4 import BeautifulSoup

src, out = sys.argv[1], sys.argv[2]
SKIP = {"pricing", "longdistance-detailed"}
DROP_GROUPS = {"5-Star Rating", "Revision of Rating"}

def clean(t):
    return re.sub(r"\s+", " ", t or "").strip()

def own_table(node, root):
    # en yakın data-table atası root mu?
    p = node.find_parent("div", class_="data-table")
    return p is root

def parse(path):
    s = BeautifulSoup(open(path, encoding="utf-8").read(), "lxml")
    d = {"sections": [], "charge": {}}
    h1 = s.select_one("header.sub-header h1")
    d["title"] = clean(h1.get_text(" ")) if h1 else None
    # kullanılabilirlik (ülke bazlı)
    avail = []
    for blk in s.select("#pricing .inline-block"):
        h = blk.find("h2")
        if h and "Available" in h.get_text():
            for tr in blk.select("tr"):
                td = tr.find_all("td")
                if len(td) == 2:
                    avail.append([clean(td[0].get_text()), clean(td[1].get_text())])
    d["availability"] = avail
    for dt in s.select("div.data-table"):
        h2 = dt.find("h2")
        sid = dt.get("id")
        if not sid and h2:
            t0 = clean(h2.get_text(" ")).lower()
            sid = "safety" if t0.startswith("safety") else ("misc" if t0.startswith("misc") else None)
        if not sid or sid in SKIP:
            continue
        title = clean(h2.find(string=True, recursive=False) if h2 else "")
        sub = None
        if h2:
            sp = h2.find("span", class_=lambda c: c != "rating-value" and c != "stars")
            rv = h2.select_one(".rating-value")
            sub = clean(rv.get_text()) if rv else (clean(sp.get_text()) if sp else None)
        sec = {"id": sid, "title": title, "sub": sub, "groups": []}
        group = {"name": None, "rows": []}
        for el in dt.find_all(["h3", "tr"]):
            if not own_table(el, dt):
                continue
            if el.name == "h3":
                if group["rows"]:
                    sec["groups"].append(group)
                group = {"name": clean(el.get_text(" ")), "rows": []}
            else:
                td = el.find_all("td", recursive=False)
                if len(td) == 2:
                    group["rows"].append([clean(td[0].get_text(" ")), clean(td[1].get_text(" "))])
        if group["rows"]:
            sec["groups"].append(group)
        sec["groups"] = [g for g in sec["groups"] if g["name"] not in DROP_GROUPS]
        if sec["groups"]:
            d["sections"].append(sec)
    for cid in ("charge-table", "fastcharge-table"):
        ct = s.find(id=cid)
        if not ct:
            continue
        tables = []
        for t in ct.select("table"):
            if "chargecurve" in (t.get("class") or []):
                continue
            ths = [clean(th.get_text(" ")) for th in t.select("tr th")]
            rows = []
            for tr in t.select("tr"):
                tds = tr.find_all("td", recursive=False)
                if len(tds) >= 3:
                    rows.append([clean(x.get_text(" ")) for x in tds])
            if rows:
                tables.append({"head": ths, "rows": rows})
        curve = ct.select_one(".chargecurve img")
        d["charge"][cid] = {"tables": tables, "curve": bool(curve)}
    return d

res = {}
for f in sorted(os.listdir(src)):
    if f.endswith(".html"):
        try:
            res[int(f[:-5])] = parse(os.path.join(src, f))
        except Exception as e:
            print("HATA", f, e)
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False)
print(len(res), "detay")
