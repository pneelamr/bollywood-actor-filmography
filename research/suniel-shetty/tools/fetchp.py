"""fetchp.py LO HI [pid=Title ...] -> resolves each person's article, prints short description + lead start."""
import sys, json, re, time
from common import *
lo, hi = int(sys.argv[1]), int(sys.argv[2])
over = dict(a.split("=", 1) for a in sys.argv[3:])
links = json.load(open(W / f"links_{lo}_{hi}.json"))
tf = W / f"titles_{lo}_{hi}.json"
titles = json.load(open(tf)) if tf.exists() else {}
for p in batch(lo, hi):
    pid = p["person_id"]
    if pid in titles and pid not in over:
        continue
    t = over.get(pid) or (links[pid][0][0] if links.get(pid) else p["name"])
    if t == "-":
        titles[pid] = None; print(pid, p["name"], "-> forced none"); continue
    if not ew.page_file(W, t).exists(): time.sleep(1.0)
    res, txt = ew.ensure_page(W, t)
    titles[pid] = res
    if not txt:
        print(f"{pid} {p['name']} -> [{t}] MISSING"); continue
    sd = re.search(r"\{\{\s*short description\s*\|([^}]*)\}\}", txt, re.I)
    lead = ew.clean(ew.lead(txt))[:220].replace("\n", " ")
    print(f"{pid} {p['name']} -> [{res}] SD={sd.group(1).strip() if sd else None} | {lead}")
json.dump(titles, open(tf, "w"), indent=1)
