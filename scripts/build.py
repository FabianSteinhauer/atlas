"""Baut data.json aus der öffentlichen WordPress.com-API von unterdemgesetz.de.

Sachregister = Kategorien, Personen- und Ortsregister = Schlagwörter.
Ein Schlagwort gilt als Ort, wenn in seiner Beschreibung in WordPress Koordinaten stehen
(z. B. "-8.05, -34.88") oder wenn sein Slug in orte.json steht.
"""
import html, json, re, sys, urllib.request, datetime

API = "https://public-api.wordpress.com/wp/v2/sites/unterdemgesetz.de/"


def get_all(endpoint, fields):
    out, page = [], 1
    while True:
        url = f"{API}{endpoint}?per_page=100&page={page}&_fields={fields}"
        req = urllib.request.Request(url, headers={"User-Agent": "atlas-build"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                batch = json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 400 and page > 1:
                break
            raise
        if not batch:
            break
        out += batch
        if len(batch) < 100:
            break
        page += 1
    return out


COORDS = re.compile(r"(-?\d{1,2}(?:[.,]\d+)?)\s*[,;/ ]\s*(-?\d{1,3}(?:[.,]\d+)?)")


def coords(text):
    m = COORDS.search(html.unescape(re.sub(r"<[^>]+>", " ", text or "")))
    if not m:
        return None
    lat, lon = (float(x.replace(",", ".")) for x in m.groups())
    if -90 <= lat <= 90 and -180 <= lon <= 180:
        return {"lat": lat, "lon": lon}
    return None


def main():
    places = json.load(open("orte.json", encoding="utf-8"))
    posts = get_all("posts", "id,date,link,title,categories,tags")
    tags = {t["id"]: t for t in get_all("tags", "id,name,slug,link,description")}
    for t in tags.values():
        c = coords(t.get("description"))
        if c:
            places[t["slug"]] = c
    cats = {c["id"]: c for c in get_all("categories", "id,name,slug,link")}
    terms, out = {}, []
    for p in sorted(posts, key=lambda p: p["date"], reverse=True):
        ids = []
        for c in p["categories"]:
            c = cats[c]
            k = "c%d" % c["id"]
            terms.setdefault(k, dict(id=k, kind="sach", name=html.unescape(c["name"]), url=c["link"]))
            ids.append(k)
        for t in p["tags"]:
            t = tags[t]
            k = t["slug"]
            if k not in terms:
                d = dict(id=k, kind="ort" if k in places else "person", name=html.unescape(t["name"]), url=t["link"])
                if k in places:
                    d.update(places[k])
                terms[k] = d
            ids.append(k)
        title = html.unescape(p["title"]["rendered"]).replace("\xa0", " ")
        out.append(dict(id=p["id"], date=p["date"][:10], url=p["link"], title=title, terms=ids))
    built = datetime.date.today().isoformat()
    json.dump(dict(built=built, posts=out, terms=list(terms.values())),
              open("data.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"{len(out)} Beiträge, {len(terms)} Register-Einträge")
    unplaced = [t["name"] for t in terms.values() if t["kind"] == "person" and "," not in t["name"]]
    if unplaced:
        print("Schlagwörter ohne Komma (Ort ohne Koordinaten in orte.json?):", ", ".join(unplaced))


if __name__ == "__main__":
    sys.exit(main())
