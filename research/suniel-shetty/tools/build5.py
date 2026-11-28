"""build5.py (build4 + optional 6th SRC element: dict of field overrides, e.g. publisher/notes) HANDMODULE LO HI SRCNUM -> S{n}.json, C{n}.json + checks."""
import sys, json, re, importlib, datetime
from common import *
mod, lo, hi, n0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
TODAY = datetime.date.today().isoformat()
M = importlib.import_module(mod)
ids, srows = {}, []
for i, item in enumerate(M.SRC):
    key, title, url, claims, kind = item[:5]; extra = item[5] if len(item) > 5 else {}
    sid = f"SOURCE-{n0 + i:03d}"; ids["@" + key] = sid
    srows.append({"source_id": sid, "title": title, "publisher": "Wikipedia", "url": url, "access_date": TODAY,
                  "claims": claims, "source_type": "Reference encyclopedia" if kind == "a" else "Reference encyclopedia (search results)",
                  "reliability": "C", "notes": M.ART if kind == "a" else M.SRN})
    srows[-1].update(extra)
existing = {s["source_id"] for s in SOURCES}
assert not (set(ids.values()) & existing), "source id collision"
rn = {r["name"].lower(): r for r in ROSTER}
rows, problems = [], []
for p in batch(lo, hi):
    pid = p["person_id"]; h = M.H.get(pid)
    if not h: problems.append(f"{pid} missing hand row"); continue
    fids = p["film_ids"]
    titles = {fl(FILMS[f]): f for f in fids}
    if h["mic"] not in titles: problems.append(f"{pid} mic {h['mic']!r} not in {list(titles)}")
    key = titles.get(h["mic"])
    order = ([key] if key else []) + [f for f in fids if f != key]
    fsrc = [film_src(f)["source_id"] for f in order if film_src(f)]
    psrc = [ids.get(x, x) for x in h["src"]]
    for x in psrc:
        if x.startswith("@") or (x not in existing and x not in ids.values()): problems.append(f"{pid} bad source {x}")
    src = list(dict.fromkeys(psrc + fsrc))
    row = {"person_id": pid, "name": p["name"], "function": h.get("f", p["functions"])}
    if h.get("by"): row["birth_year"] = h["by"]
    if h.get("dy"): row["death_year"] = h["dy"]
    if h.get("ya"): row["years_active"] = h["ya"]
    row.update({"industry": h["ind"], "career_background": h["cb"], "debut": h["deb"], "recurring_themes": h["rt"],
                "creative_style": h["cs"], "major_awards": h["aw"], "historical_importance": h["hi"], "major_works": h["mw"],
                "relationship_with_actor": h["rel"], "most_important_collaboration": h["mic"], "biography": h["bio"],
                "collaboration_film_ids": "; ".join(fids), "source_ids": "; ".join(src), "confidence": h["conf"]})
    rows.append(row)
    txt = " ".join(str(v) for v in row.values())
    for bad in ["this workbook", "With Kapoor", "With Bachchan", "With Khan:", "Elsewhere, Shetty"]:
        if bad in txt: problems.append(f"{pid} contains {bad!r}")
    # 'have rows of their own' / 'has its own row' claims
    for m in re.finditer(r"([^.]*?)\s+(?:have rows of their own|has a row of its own|has its own row|have a row here|has a row here|has a row in this sheet|both of whom have rows here|its own row)", h["bio"] + " " + h["rel"]):
        chunk = re.sub(r"^.*?(?:\)|;|:)\s*", "", m.group(1))
        for nm in re.split(r",\s*|\s+and\s+", chunk.replace("(its", "")):
            nm = nm.strip(" ()").replace("the writers ", "")
            if nm and nm[0].isupper() and nm.lower() not in rn and not nm.startswith(("Vishal–Shekhar (", "Lyca")):
                problems.append(f"{pid} row-claim not in roster: {nm!r}")
    wc = len(h["bio"].split())
    print(f"{pid} {p['name'][:28]:28} films={len(fids)} bio={wc}w conf={h['conf']} src={row['source_ids']}")
json.dump(srows, open(W / f"S{lo}.json", "w"), indent=1, ensure_ascii=False)
json.dump(rows, open(W / f"C{lo}.json", "w"), indent=1, ensure_ascii=False)
print(f"{len(rows)} rows, {len(srows)} sources {srows[0]['source_id']}–{srows[-1]['source_id']}")
print("PROBLEMS:" if problems else "no problems", *problems, sep="\n  ")
