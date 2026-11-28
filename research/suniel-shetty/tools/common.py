"""Shared helpers for Suniel Shetty phase 3. Scripts live in the repo; downloads and batch outputs go to the work
directory W (env P3_WORK, default ~/.cache/filmography/suniel-shetty-p3), which is outside Google Drive sync."""
import json, os, re, sys, urllib.parse
from pathlib import Path
PROJ = Path(__file__).resolve().parents[3]
R = PROJ / "research/suniel-shetty"
S = PROJ / ".claude/skills/bollywood-actor-filmography/scripts"
W = Path(os.environ.get("P3_WORK") or Path.home() / ".cache/filmography/suniel-shetty-p3")
W.mkdir(parents=True, exist_ok=True)
sys.path.insert(1, str(W))  # hand modules (b8a.py, ...) may live in the work directory
sys.path.insert(0, str(S))
import extract_wiki as ew  # noqa

def load(name): return json.loads((R / name).read_text())
ROSTER = load("collaborator_roster.json")
RID = {r["person_id"]: r for r in ROSTER}
FILMS = {f["film_id"]: f for f in load("films.json")}
SOURCES = load("sources.json")

def film_src(fid):
    for s in SOURCES:
        if s.get("film_ids") == [fid] and "wikipedia.org/wiki/" in (s.get("url") or ""):
            return s
    return None

def film_title(fid):
    s = film_src(fid)
    return urllib.parse.unquote(s["url"].split("/wiki/", 1)[1]).replace("_", " ") if s else None

def film_text(fid):
    t = film_title(fid)
    return (ew.ensure_page(W, t)[1] or "") if t else ""

def batch(lo, hi):
    return [r for r in ROSTER if lo <= int(r["person_id"][7:]) <= hi]

def fl(f):
    return f"{f['title']} ({str(f.get('release_date',''))[:4]})"

PRIOR_ACTORS = ["aamir-khan", "amitabh-bachchan", "rishi-kapoor", "shah-rukh-khan", "shashi-kapoor"]
def priors(name):
    out = []
    for a in PRIOR_ACTORS:
        for row in json.loads((PROJ / "research" / a / "collaborators.json").read_text()):
            if row["name"].lower() == name.lower():
                out.append((a, row))
    return out
