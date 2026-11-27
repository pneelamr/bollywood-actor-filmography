"""inpage.py PID[:term] ... -> lines of each film's wikitext (and optional extra page) containing the name."""
import sys, re
from common import *
def cut(s, n=230): s = re.sub(r"\s+", " ", s); return s if len(s) <= n else s[:n] + "…"
for arg in sys.argv[1:]:
    pid, _, term = arg.partition(":")
    p = RID[pid]; term = term or p["name"]
    print(f"== {pid} {p['name']} [{term}]")
    for fid in p["film_ids"]:
        txt = film_text(fid)
        lines = [l for l in txt.split("\n") if term.lower() in l.lower()]
        for l in lines[:4]: print(f"  {FILMS[fid]['title']}: {cut(ew.clean(l) or l)}")
