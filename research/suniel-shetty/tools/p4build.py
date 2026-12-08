"""Build a phase-4 cast batch from a hand module: python3 p4build.py MOD START
Assigns CAST ids from START in film order, attaches each film's own source id (or plus the row's src), checks each
actor and character against the film's article (or the cited sources' claims), writes W/p4/CAST{START}.json."""
import importlib, json, re, sys
from common import W, SOURCES, FILMS
from p4x import page

mod, start = sys.argv[1], int(sys.argv[2])
rows = importlib.import_module(mod).ROWS
order = {fid: i for i, fid in enumerate(sorted(FILMS))}
rows = sorted(enumerate(rows), key=lambda x: (order[x[1]["film_id"]], x[0]))
SID = {s["source_id"]: s for s in SOURCES}
out, problems, seen = [], [], set()
norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower())
for n, (_, r) in enumerate(rows, start):
    fid = r["film_id"]
    extra = r.pop("_src", None) or []
    extra = extra if isinstance(extra, list) else [extra]
    own, _, text = page(fid)
    sids = ([own["source_id"]] if own else []) + [x for x in extra if not own or x != own["source_id"]]
    if not sids:
        problems.append(f"{fid}: no own source; give src=")
    hay = text + " ".join(json.dumps(SID[x], ensure_ascii=False) for x in sids)
    h = norm(hay)
    if not all(t in h for t in norm(r["actor"]).split()):
        problems.append(f"{fid} actor not in source text: {r['actor']}")
    if r.get("character") and not any(t in h for t in norm(r["character"]).split() if len(t) > 3):
        problems.append(f"{fid} character not in source text: {r['actor']} = {r['character']}")
    if re.search(r"sh?etty", r["actor"], re.I) and "suniel" in r["actor"].lower():
        problems.append(f"{fid} row names the selected actor")
    if (fid, r["actor"]) in seen:
        problems.append(f"{fid} duplicate actor {r['actor']}")
    seen.add((fid, r["actor"]))
    out.append({"cast_id": f"CAST-{n:03d}", **r, "source_ids": "; ".join(sids)})
(W / "p4").mkdir(exist_ok=True)
p = W / "p4" / f"CAST{start}.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
films = sorted({r["film_id"] for r in out})
print(f"{len(out)} rows CAST-{start:03d}-{start + len(out) - 1:03d} over {len(films)} films -> {p}")
print("PROBLEMS:", "\n  ".join(problems) if problems else "none")
