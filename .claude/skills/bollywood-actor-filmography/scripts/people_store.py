"""Shared collaborator store: one record per collaborator across every actor's research.

The store is research/_people/people.json. Each actor's research directory stays self-contained (the build reads
only collaborators.json and sources.json), so the store is optional: a run without it works as before. With it, a
collaborator already researched for an earlier actor is not researched again. Their shared facts and sources are
copied in from the store, and only the fields about this actor are written by hand.

usage (run from the project root):
  people_store.py seed RESEARCH_ROOT [--fresh] [--dry-run]
        build the store from every actor directory's collaborators.json, keeping existing COLLAB ids unless --fresh.
        research/_people/identity.json lists rows known to be one person under different spellings ("same", with
        the evidence) and unproven candidates ("possible", added to each record's review list)
  people_store.py match RESEARCH_DIR [--write] [--link PERSON-001=COLLAB-0001 ...]
        link the actor's frozen roster to store records; --write adds store_id to the matched roster entries
  people_store.py prefill RESEARCH_DIR LO HI -o OUT.json [--dry-run]
        for roster entries PERSON-LO..HI with a store_id: rows holding the shared fields, with the store's
        sources copied into sources.json under new SOURCE ids; layer the hand rows over OUT.json with
        merge_collaborators.py --layer
  people_store.py sync RESEARCH_DIR [--adopt] [--dry-run]
        after phase 3: register the actor's rows in the store and report where they disagree with it;
        --adopt takes the actor's values for shared fields that differ
  people_store.py report [--review]
        counts, and with --review every conflict, review note and title variant

--store PATH, given before the command, points any command at another store file.

Identity: a record is keyed on the person's Wikipedia article when a row cites one whose title matches the name
(same words, the name's words contained in the title, or initials: "S. D. Burman" = "Sachin Dev Burman"), and
otherwise on the normalised name and the aliases seen. A cited article whose title does not match the name (a
banner citing its founder's article) is kept as a source but never used for identity. Ambiguous names and homonyms
are flagged in the record's "review" list, and other article titles for the same person go in "title_variants",
rather than being resolved silently.
"""
import argparse, difflib, json, re, sys, urllib.parse
from pathlib import Path

SHARED = ["birth_year", "death_year", "years_active", "industry", "career_background", "debut", "major_works",
          "recurring_themes", "creative_style", "major_awards", "historical_importance"]
HARD = ["birth_year", "death_year"]
CHECKED = HARD + ["years_active"]             # differing values are recorded as conflicts
TEXT = [f for f in SHARED if f not in HARD + ["years_active", "industry"]]
CONF = {"High": 3, "Medium": 2, "Low": 1, "Unknown": 0}
SRC_KEYS = ["title", "publisher", "url", "access_date", "claims", "source_type", "reliability", "notes"]
COMMON_SURNAMES = {"khan", "kapoor"}          # too common in collaborator text to signal the actor


def split_ids(v):
    if not v:
        return []
    return [x.strip() for x in (v if isinstance(v, list) else str(v).split(";")) if x.strip()]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def tokens(s):
    return re.findall(r"[a-z0-9]+", (s or "").lower())


def strip_disambig(title):
    return re.sub(r"\s*\([^)]*\)$", "", title or "")


def wiki_title(url):
    m = re.match(r"https?://en\.(?:m\.)?wikipedia\.org/wiki/([^?#]+)", url or "")
    return urllib.parse.unquote(m.group(1)).replace("_", " ") if m else None


def title_matches(name, title):
    a, b = tokens(name), tokens(strip_disambig(title))
    if not a or not b:
        return False
    if a == b or norm(name) == norm(strip_disambig(title)):
        return True
    it = iter(b)
    if len(a) < len(b) and len("".join(a)) >= 5 and all(t in it for t in a):
        return True                                   # "Pritam" -> "Pritam Chakraborty"
    if len(a) == len(b) and a[-1] == b[-1] and all(x == y or (len(x) == 1 and y.startswith(x)) for x, y in zip(a, b)):
        return True                                   # "S. D. Burman" -> "Sachin Dev Burman"
    return difflib.SequenceMatcher(None, norm(name), norm(strip_disambig(title))).ratio() >= 0.9


def skey(s):
    """A source's identity: its URL with percent-escapes decoded, or title and publisher for print sources.
    Rows cite the same article as "Sachin–Jigar" and "Sachin%E2%80%93Jigar", so the raw URL is not a reliable key."""
    return urllib.parse.unquote(s["url"]) if s.get("url") else f"{s.get('title')}|{s.get('publisher')}"


def dump(path, data, indent=1):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n")


def dump_like(path, rows, style_from):
    raw = style_from.read_text()
    dump(path, rows, 2 if raw.startswith("[\n  ") else 1)


class Actor:
    """One actor's research directory, with what the store needs from it."""

    def __init__(self, d):
        self.dir = Path(d)
        self.slug = self.dir.name
        meta = json.loads((self.dir / "meta.json").read_text())
        self.name = meta.get("actor") or self.slug.replace("-", " ").title()
        parts = self.name.split()
        terms = [re.escape(self.name), re.escape(parts[0])]
        if len(parts) > 1 and parts[-1].lower() not in COMMON_SURNAMES:
            terms.append(re.escape(parts[-1]))
        if len(parts) > 1:                            # "With Kapoor: ..." names the actor even for a common surname
            terms.append(r"With " + re.escape(parts[-1]))
        self.taint_re = re.compile(r"\b(?:" + "|".join(terms) + r")\b")
        self.sources = json.loads((self.dir / "sources.json").read_text())
        self.S = {s["source_id"]: s for s in self.sources}
        self.film_urls = {s.get("url") for s in self.sources if s.get("film_ids") and s.get("film_ids") not in ("[]", [])}
        p = self.dir / "collaborators.json"
        self.rows = json.loads(p.read_text()) if p.exists() else []
        p = self.dir / "collaborator_roster.json"
        self.roster = json.loads(p.read_text()) if p.exists() else []

    def tainted(self, v):
        return isinstance(v, str) and bool(self.taint_re.search(v))

    def own_sources(self, row):
        """The row's sources that are about the person, not a film."""
        out = []
        for sid in split_ids(row.get("source_ids")):
            s = self.S.get(sid)
            if s and s.get("url") not in self.film_urls and not (s.get("film_ids") and s.get("film_ids") not in ("[]", [])):
                out.append(s)
        return out

    def identity_title(self, row):
        cands = [t for t in (wiki_title(s.get("url")) for s in self.own_sources(row)) if t and title_matches(row["name"], t)]
        return max(cands, key=lambda t: difflib.SequenceMatcher(None, norm(t), norm(row["name"])).ratio()) if cands else None

    def recency(self, row):
        return max([s.get("access_date") or "" for s in self.own_sources(row)] or [""])


class Store:
    def __init__(self, path):
        self.path = Path(path)
        self.recs = json.loads(self.path.read_text()) if self.path.exists() else []
        self.reindex()

    def reindex(self):
        self.by_id = {r["store_id"]: r for r in self.recs}
        self.by_app, self.by_title, self.by_name = {}, {}, {}
        for r in self.recs:
            for a in r["appearances"]:
                self.by_app[(a["actor"], a["person_id"])] = r["store_id"]
            for t in [r.get("wikipedia_title")] + r.get("title_variants", []):
                if t:
                    self.by_title[norm(t)] = r["store_id"]
            for n in [r["name"]] + r.get("aliases", []) + [strip_disambig(r.get("wikipedia_title") or "")]:
                if n:
                    self.by_name.setdefault(norm(n), set()).add(r["store_id"])

    def new_id(self):
        n = max([int(r["store_id"].split("-")[1]) for r in self.recs] or [0]) + 1
        return f"COLLAB-{n:04d}"

    def find(self, actor, row, title, linked=None):
        """-> (store_id or None, note)."""
        sid = self.by_app.get((actor.slug, row["person_id"])) or linked
        if sid:
            return sid, None
        if title and norm(title) in self.by_title:
            return self.by_title[norm(title)], None
        ids = self.by_name.get(norm(row["name"]), set())
        if len(ids) == 1:
            sid = next(iter(ids))
            rt = self.by_id[sid].get("wikipedia_title")
            if title and rt and norm(title) != norm(rt):
                if norm(strip_disambig(title)) == norm(strip_disambig(rt)):
                    return None, f"homonym of {sid} ({rt}); kept separate"
            return sid, None
        if len(ids) > 1:
            return None, f"ambiguous name; candidates {sorted(ids)}"
        return None, None

    def add_row(self, actor, row, linked=None, adopt=False, log=None):
        ref = f"{actor.slug}/{row['person_id']}"
        title = actor.identity_title(row)
        sid, note = self.find(actor, row, title, linked)
        if sid is None:
            rec = {"store_id": self.new_id(), "name": row["name"], "aliases": [], "wikipedia_title": title,
                   "from": ref, "appearances": [], "sources": []}
            self.recs.append(rec)
            created = True
        else:
            rec, created = self.by_id[sid], False
        if note:
            rec.setdefault("review", [])
            if f"{ref}: {note}" not in rec["review"]:
                rec["review"].append(f"{ref}: {note}")
        if title and not rec.get("wikipedia_title"):
            rec["wikipedia_title"] = title
        elif title and norm(title) != norm(rec["wikipedia_title"]) and title not in rec.setdefault("title_variants", []):
            rec["title_variants"].append(title)
        if not rec.get("title_variants"):
            rec.pop("title_variants", None)
        if norm(row["name"]) != norm(rec["name"]) and row["name"] not in rec["aliases"]:
            rec["aliases"].append(row["name"])
        app = {"actor": actor.slug, "person_id": row["person_id"], "name": row["name"], "function": row.get("function"),
               "films": len(split_ids(row.get("collaboration_film_ids"))), "confidence": row.get("confidence")}
        rec["appearances"] = [a for a in rec["appearances"] if (a["actor"], a["person_id"]) != (actor.slug, row["person_id"])] + [app]
        self.merge_fields(actor, rec, row, ref, adopt, log)
        for s in actor.own_sources(row):
            have = next((x for x in rec["sources"] if skey(x) == skey(s)), None)
            if have:
                if ref not in have["cited_by"]:
                    have["cited_by"].append(ref)
            else:
                rec["sources"].append({**{k: s[k] for k in SRC_KEYS if s.get(k) is not None}, "cited_by": [ref]})
        self.reindex()
        return rec, created

    def merge_fields(self, actor, rec, row, ref, adopt, log):
        spec = rec.setdefault("actor_specific", [])
        filled = rec.setdefault("filled_from", {})
        for f in SHARED:
            v = row.get(f)
            if v is None or v == "":
                continue
            t = f in TEXT and actor.tainted(v)
            cur = rec.get(f)
            if cur is None or (f in spec and not t) or (adopt and not t and cur != v):
                if adopt and cur is not None and cur != v and log is not None:
                    log.append(f"{rec['store_id']} {f}: adopted {ref}")
                rec[f] = v
                filled[f] = ref
                if t and f not in spec:
                    spec.append(f)
                elif not t and f in spec:
                    spec.remove(f)
            elif f in CHECKED and (norm(str(v)) if f == "years_active" else v) != (norm(str(cur)) if f == "years_active" else cur):
                c = rec.setdefault("conflicts", {}).setdefault(f, {})
                c.setdefault(str(cur), [filled.get(f, rec["from"])])
                if ref not in c.setdefault(str(v), []):
                    c[str(v)].append(ref)
        for k in [k for k, v in filled.items() if v == rec["from"]]:
            del filled[k]
        for k in ("actor_specific", "filled_from"):
            if not rec[k]:
                del rec[k]

    def save(self):
        order = ["store_id", "name", "aliases", "wikipedia_title", "title_variants"] + SHARED + [
            "actor_specific", "from", "filled_from", "conflicts", "identity_notes", "review", "appearances", "sources"]
        for r in self.recs:                           # one entry per source: fold same-key entries into the first
            kept = {}
            for s in r["sources"]:
                k = kept.setdefault(skey(s), s)
                if k is not s:
                    k["cited_by"] += [c for c in s["cited_by"] if c not in k["cited_by"]]
            r["sources"] = list(kept.values())
        self.recs =[{k: r[k] for k in order if k in r} for r in sorted(self.recs, key=lambda r: r["store_id"])]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        dump(self.path, self.recs)


def store_path(a, research):
    return Path(a.store) if a.store else Path(research).parent / "_people" / "people.json"


def actor_dirs(root):
    return [d for d in sorted(Path(root).iterdir()) if d.is_dir() and not d.name.startswith("_")
            and (d / "collaborators.json").exists() and (d / "meta.json").exists()]


def cmd_seed(a):
    st = Store(Path(a.store) if a.store else Path(a.root) / "_people" / "people.json")
    if a.fresh:
        st.recs = []
        st.reindex()
    actors = [Actor(d) for d in actor_dirs(a.root)]
    rows = [(act, r) for act in actors for r in act.rows]
    # best row first: confidence, then the most recent access date among its own sources, then fields filled
    rows.sort(key=lambda x: (-CONF.get(x[1].get("confidence"), 0), "".join(chr(0x10FFFF - ord(c)) for c in x[0].recency(x[1])),
                             -sum(1 for f in SHARED if x[1].get(f)), x[0].slug, x[1]["person_id"]))
    before = len(st.recs)
    idp = st.path.parent / "identity.json"
    ident = json.loads(idp.read_text()) if idp.exists() else {}
    group = {ref: i for i, g in enumerate(ident.get("same", [])) for ref in g["refs"]}
    group_sid = {}
    for act, r in rows:
        gi = group.get(f"{act.slug}/{r['person_id']}")
        rec, _ = st.add_row(act, r, group_sid.get(gi))
        if gi is not None:
            group_sid.setdefault(gi, rec["store_id"])
            note = "same person as " + ", ".join(x for x in ident["same"][gi]["refs"]) + ": " + ident["same"][gi]["evidence"]
            if note not in rec.setdefault("identity_notes", []):
                rec["identity_notes"].append(note)
    for g in ident.get("possible", []):
        sids = list(dict.fromkeys(st.by_app[tuple(ref.split("/"))] for ref in g["refs"] if tuple(ref.split("/")) in st.by_app))
        for sid in sids:
            note = "possibly the same as " + ", ".join(f"{x} {st.by_id[x]['name']}" for x in sids if x != sid) + ": " + g["note"]
            if note not in st.by_id[sid].setdefault("review", []):
                st.by_id[sid]["review"].append(note)
    report(st, f"seeded from {len(actors)} actors, {len(rows)} rows; {len(st.recs) - before} new records")
    if not a.dry_run:
        st.save()
        print("wrote", st.path)


def cmd_match(a):
    act = Actor(a.research)
    st = Store(store_path(a, a.research))
    links = dict(x.split("=", 1) for x in a.link or [])
    known = possible = 0
    for r in act.roster:
        sid = links.get(r["person_id"])
        ids = {sid} if sid else st.by_name.get(norm(r["name"]), set()) | ({st.by_title[norm(r["name"])]} if norm(r["name"]) in st.by_title else set())
        if len(ids) == 1:
            sid = next(iter(ids))
            rec = st.by_id[sid]
            r["store_id"] = sid
            known += 1
            fn = "; ".join(sorted({x["function"] or "" for x in rec["appearances"]}))
            print(f"  {r['person_id']} {r['name']!r} ({r.get('functions')}) -> {sid} {rec['name']!r} [{fn}]")
            continue
        r.pop("store_id", None)
        cands = ids or {s for n, ss in st.by_name.items() for s in ss
                        if n and (title_matches(r["name"], st.by_id[s]["name"]) or title_matches(st.by_id[s]["name"], r["name"]))}
        if cands:
            possible += 1
            print(f"? {r['person_id']} {r['name']!r} ({r.get('functions')}): "
                  + "; ".join(f"{s} {st.by_id[s]['name']!r}" for s in sorted(cands)[:5]) + "  (confirm with --link)")
    print(f"{known} of {len(act.roster)} roster entries matched, {possible} possible matches to confirm, "
          f"{len(act.roster) - known - possible} new")
    if a.write:
        dump_like(act.dir / "collaborator_roster.json", act.roster, act.dir / "collaborator_roster.json")
        print("wrote store_id into", act.dir / "collaborator_roster.json")


def cmd_prefill(a):
    act = Actor(a.research)
    st = Store(store_path(a, a.research))
    lo, hi = int(a.lo.split("-")[-1]), int(a.hi.split("-")[-1])
    by_url = {skey(s): s["source_id"] for s in act.sources}
    nxt = max(int(s["source_id"].split("-")[1]) for s in act.sources) + 1 if act.sources else 1
    width = max([len(s["source_id"].split("-")[1]) for s in act.sources] or [3])
    new_src, out = [], []
    for r in act.roster:
        if not (lo <= int(r["person_id"].split("-")[1]) <= hi) or not r.get("store_id"):
            continue
        rec = st.by_id.get(r["store_id"])
        if not rec:
            print(f"{r['person_id']}: store_id {r['store_id']} not in the store")
            continue
        row = {"person_id": r["person_id"], "name": r["name"], "function": r.get("functions")}
        spec = set(rec.get("actor_specific", []))
        for f in SHARED:
            if rec.get(f) is not None and f not in spec:
                row[f] = rec[f]
        refs = {rec["from"], *rec.get("filled_from", {}).values()}
        sids = []
        for s in rec["sources"]:
            if not (refs & set(s["cited_by"]) or wiki_title(s.get("url")) == rec.get("wikipedia_title")):
                continue
            if skey(s) not in by_url:
                sid = f"SOURCE-{nxt:0{width}d}"
                nxt += 1
                note = (s.get("notes") or "").rstrip()
                new_src.append({"source_id": sid, **{k: s[k] for k in SRC_KEYS if k in s},
                                "notes": (note + " " if note else "") + f"Copied from the shared collaborator store ({rec['store_id']})."})
                by_url[skey(s)] = sid
            sids.append(by_url[skey(s)])
        row["source_ids"] = "; ".join(dict.fromkeys(sids))
        out.append(row)
        missing = [f for f in SHARED if f not in row and f not in HARD]  # birth/death years are often legitimately unknown
        print(f"  {r['person_id']} {r['name']!r} <- {rec['store_id']}: {sum(f in row for f in SHARED)} shared fields, "
              f"{len(sids)} sources" + (f"; write: {', '.join(missing)}" if missing else ""))
    print(f"{len(out)} rows prefilled, {len(new_src)} sources to copy (SOURCE ids from {new_src[0]['source_id'] if new_src else '-'})")
    print("still to write by hand for each: relationship_with_actor, most_important_collaboration, biography, confidence"
          " (and any field listed above)")
    if not a.dry_run:
        dump(Path(a.out), out)
        if new_src:
            dump_like(act.dir / "sources.json", act.sources + new_src, act.dir / "sources.json")
        print("wrote", a.out, "and", len(new_src), "source rows")


def cmd_sync(a):
    act = Actor(a.research)
    st = Store(store_path(a, a.research))
    links = {r["person_id"]: r.get("store_id") for r in act.roster}
    created = linked = 0
    log = []
    before = {r["store_id"]: json.dumps({f: r.get(f) for f in HARD + ["conflicts"]}) for r in st.recs}
    for row in act.rows:
        rec, c = st.add_row(act, row, links.get(row["person_id"]), a.adopt, log)
        created += c
        linked += not c
    changed = [r["store_id"] for r in st.recs if r["store_id"] in before
               and before[r["store_id"]] != json.dumps({f: r.get(f) for f in HARD + ["conflicts"]})]
    print(f"{act.slug}: {linked} rows linked to existing records, {created} new records")
    print("\n".join(log) or "")
    if changed:
        print("records whose birth/death years or conflicts changed:", ", ".join(changed))
    if not a.dry_run:
        st.save()
        print("wrote", st.path)


def report(st, head=""):
    multi = [r for r in st.recs if len({x["actor"] for x in r["appearances"]}) > 1]
    print(head)
    print(f"records {len(st.recs)}; in 2+ actors {len(multi)}; with wikipedia_title {sum(1 for r in st.recs if r.get('wikipedia_title'))}")
    print(f"hard-fact conflicts {sum(1 for r in st.recs if r.get('conflicts'))}; flagged for review {sum(1 for r in st.recs if r.get('review'))}; "
          f"title variants {sum(1 for r in st.recs if r.get('title_variants'))}; fields only in actor-specific wording "
          f"{sum(len(r.get('actor_specific', [])) for r in st.recs)}")


def cmd_report(a):
    st = Store(Path(a.store) if a.store else Path("research/_people/people.json"))
    report(st)
    if a.review:
        for r in st.recs:
            for k in ("conflicts", "review", "title_variants"):
                if r.get(k):
                    print(f"{r['store_id']} {r['name']!r} {k}: {json.dumps(r[k], ensure_ascii=False)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--store", help="store file (default: <research root>/_people/people.json)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("seed"); p.add_argument("root"); p.add_argument("--dry-run", action="store_true")
    p.add_argument("--fresh", action="store_true", help="renumber from COLLAB-0001 instead of keeping existing ids")
    p = sub.add_parser("match"); p.add_argument("research"); p.add_argument("--write", action="store_true"); p.add_argument("--link", nargs="*")
    p = sub.add_parser("prefill"); p.add_argument("research"); p.add_argument("lo"); p.add_argument("hi")
    p.add_argument("-o", "--out", required=True); p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("sync"); p.add_argument("research"); p.add_argument("--adopt", action="store_true"); p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("report"); p.add_argument("--review", action="store_true")
    a = ap.parse_args()
    {"seed": cmd_seed, "match": cmd_match, "prefill": cmd_prefill, "sync": cmd_sync, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
