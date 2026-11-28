"""prep.py LO HI -> per person: films, wikilink targets for the name in those films' wikitext, priors."""
import sys, re, json, collections
from common import *
lo, hi = int(sys.argv[1]), int(sys.argv[2])
links = {}
for p in batch(lo, hi):
    cands = collections.Counter()
    name = p["name"]
    pat = re.compile(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]")
    for fid in p["film_ids"]:
        txt = film_text(fid)
        for m in pat.finditer(txt):
            tgt, disp = m.group(1).strip(), (m.group(2) or m.group(1)).strip()
            if disp.lower() == name.lower() or tgt.lower() == name.lower() or tgt.lower().startswith(name.lower() + " ("):
                cands[tgt] += 1
    links[p["person_id"]] = cands.most_common()
    fs = "; ".join(f"{fid} {fl(FILMS[fid])} [{FILMS[fid].get('role_type','')}]" for fid in p["film_ids"])
    pr = [f"{a}:{r['person_id']}" for a, r in priors(name)]
    print(f"{p['person_id']} | {name} | {p['functions']} | {fs} | links={cands.most_common(3)} | prior={pr}")
json.dump(links, open(W / f"links_{lo}_{hi}.json", "w"), indent=1)
