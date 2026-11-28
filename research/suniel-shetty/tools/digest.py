"""digest.py LO HI -> digest_LO_HI.txt"""
import sys, json, re
from common import *
lo, hi = int(sys.argv[1]), int(sys.argv[2])
titles = json.load(open(W / f"titles_{lo}_{hi}.json"))
CREDIT = ["director", "producers", "production_banner", "writers", "song_composer", "background_score_composer", "lyricist"]
def cut(s, n): s = re.sub(r"\s+", " ", s or ""); return s if len(s) <= n else s[:n] + "…"
out = []
for p in batch(lo, hi):
    pid, name = p["person_id"], p["name"]
    out.append(f"\n######## {pid} {name} | {p['functions']} | count {p['count']}")
    for fid in p["film_ids"]:
        f = FILMS[fid]; src = film_src(fid)
        cr = [k for k in CREDIT if name.lower() in str(f.get(k, "")).lower()]
        out.append(f"  {fid} {fl(f)} [{src['source_id'] if src else '-'}] dir={f.get('director')} | credit={cr} | {f.get('role_type')}: {f.get('character')} | {f.get('verdict','')} | lang={f.get('language')}")
        out.append(f"     gist: {cut(f.get('role_gist'),260)}")
        if f.get("recognition"): out.append(f"     recog: {cut(f.get('recognition'),160)}")
    t = titles.get(pid)
    if t:
        _, txt = ew.ensure_page(W, t)
        info = ew.template_params(txt, r"infobox[^|}\n]*") or {}
        keep = {k: cut(ew.clean(v), 90) for k, v in info.items() if k in ("birth_date", "death_date", "birth_place", "years_active", "occupation", "founded", "founder", "founders", "key_people", "parent", "owner", "defunct", "relatives", "genre", "spouse")}
        out.append(f"  ARTICLE [{t}] {len(txt)}B info={keep}")
        body = ew.clean(re.sub(r"\{\{[Ii]nfobox.*?\n\}\}", "", txt, flags=re.S))
        out.append("  LEAD: " + cut(ew.clean(ew.lead(txt)), 900))
        sents = ew.sentences(body)
        for fid in p["film_ids"]:
            key = re.sub(r"[:–-].*", "", FILMS[fid]["title"]).strip().lower()
            hits = [s for s in sents if key in s.lower()][:2]
            for h in hits: out.append(f"   [{FILMS[fid]['title']}] {cut(h,240)}")
        aw = [s for s in sents if re.search(r"Filmfare|National Film Award|Padma|IIFA|won the|Award for", s)][:4]
        for a in aw: out.append(f"   [award] {cut(a,200)}")
    ws = W / "ws" / f"{pid}.json"
    if ws.exists():
        d = json.load(open(ws))
        hs = [f"{h['title']} [{h['year']}] {','.join(h['fields'])}" for h in d["hits"] if h["fields"]]
        out.append(f"  WSEARCH {d['query']}: " + "; ".join(hs[:14]))
    pr = priors(name)
    if pr:
        a, row = max(pr, key=lambda x: len(x[1].get("biography", "")))
        out.append(f"  PRIOR {a}:{row['person_id']} (of {[x[0] for x in pr]})")
        for k in ("birth_year", "death_year", "years_active", "industry", "career_background", "debut", "recurring_themes", "creative_style", "major_awards", "historical_importance", "major_works"):
            if row.get(k): out.append(f"     {k}: {cut(str(row[k]),420)}")
(W / f"digest_{lo}_{hi}.txt").write_text("\n".join(out))
print(len("\n".join(out)), "chars")
