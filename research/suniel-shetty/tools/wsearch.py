"""wsearch.py PID [query] ... -> Wikipedia fulltext search for the quoted name; for each hit, the infobox
fields / sentences that contain the name. Writes ws/<pid>.json."""
import sys, json, re, time, urllib.parse, urllib.request
from common import *
UA = ew.UA
out = W / "ws"; out.mkdir(exist_ok=True)
def api(q):
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "list": "search", "srsearch": q, "srlimit": 25, "srnamespace": 0, "format": "json"})
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
                return json.load(r)["query"]["search"]
        except Exception:
            time.sleep(3 * (i + 1))
    return []
for arg in sys.argv[1:]:
    pid, _, q = arg.partition("=")
    name = RID[pid]["name"]; q = q or f'"{name}"'
    hits = api(q); time.sleep(1.2)
    res = []
    for h in hits:
        t = h["title"]
        if not ew.page_file(W, t).exists(): time.sleep(0.8)
        _, txt = ew.ensure_page(W, t)
        if not txt: continue
        key = name.split(" (")[0]
        info = ew.template_params(txt, r"infobox[^|}\n]*") or {}
        fields = [k for k, v in info.items() if key.lower() in (v or "").lower()]
        yr = re.search(r"(1[89]\d\d|20\d\d)", (info.get("released") or info.get("release_date") or info.get("release date") or ""))
        sents = [s for s in ew.sentences(ew.clean(re.sub(r"\{\{[Ii]nfobox.*?\n\}\}", "", txt, flags=re.S))) if key.lower() in s.lower()][:2]
        res.append({"title": t, "year": yr.group(1) if yr else "", "fields": fields, "sents": [s[:260] for s in sents]})
    json.dump({"query": q, "hits": res}, open(out / f"{pid}.json", "w"), indent=1, ensure_ascii=False)
    print(f"== {pid} {name} q={q} hits={len(hits)}")
    n = 0
    for r in res:
        if re.match(r"(List of|\d+(st|nd|rd|th) |.*Award)", r["title"]): continue
        ss = [x for x in r["sents"] if len(x) < 240 and "|" not in x and "==" not in x]
        if r["fields"] or ss:
            print(f"  {r['title']} [{r['year']}] {','.join(r['fields'])} :: {' | '.join(ss)[:260]}"); n += 1
        if n >= 12: break
