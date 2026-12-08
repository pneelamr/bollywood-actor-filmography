"""Phase-4 digest: per film, Shetty's role and pairings, the cast list and the plot opening.
Usage: python3 p4x.py LO HI [--plot N] [--max N]
Cast parsing handles the five failure modes earlier runs hit in extract_wiki.cast_list: wikitable casts,
a comment after the heading, {{Cast listing}}, colbegin/div col wrappers, and films whose source row is shared."""
import re, sys
from common import ew, load, FILMS, SOURCES, W
import urllib.parse

HEAD = re.compile(r"^(={2,6})\s*([^=\n]*?)\s*\1\s*(?:<!--.*?-->)?\s*$", re.M)
ROM = load("romances.json")
ACTOR = "suniel shetty"


def sect(text, rx, exclude=None):
    heads = list(HEAD.finditer(text))
    out = []
    for i, h in enumerate(heads):
        t = ew.clean(h.group(2))
        if not re.search(rx, t, re.I) or (exclude and re.search(exclude, t, re.I)):
            continue
        lv = len(h.group(1))
        end = next((g.start() for g in heads[i + 1:] if len(g.group(1)) <= lv), len(text))
        out.append(text[h.end():end])
    return "\n".join(out)


def src_for(fid):
    wp = [s for s in SOURCES if fid in (s.get("film_ids") or []) and "wikipedia.org/wiki/" in (s.get("url") or "")]
    wp.sort(key=lambda s: len(s["film_ids"]))
    return wp[0] if wp and len(wp[0]["film_ids"]) <= 3 else None


def page(fid):
    s = src_for(fid)
    if not s:
        return None, None, ""
    host = s["url"].split("//", 1)[1].split(".", 1)[0]
    title = urllib.parse.unquote(s["url"].split("/wiki/", 1)[1]).replace("_", " ")
    if host != "en":
        return s, title + f" [{host}]", ""
    return s, title, ew.ensure_page(W, title)[1] or ""


def cast(text):
    body = sect(text, r"^cast\b|cast$|starring|cast and characters")
    body = re.sub(r"\{\{\s*(cast listing|col-?begin|col-?break|div col|columns-list|col-float)[^|}\n]*\|?", "\n", body, flags=re.I)
    out = []
    for line in body.split("\n"):
        if line.lstrip().startswith("*"):
            s = ew.clean(line).lstrip("*: ").strip()
            if s:
                out.append(s)
    if not out and "{|" in body:  # wikitable
        for row in re.split(r"\n\|-[^\n]*", body):
            cells = [c for c in re.split(r"\n[|!]|\|\|", "\n" + row) if c.strip() and not c.strip().startswith(("{|", "|}", "class="))]
            cells = [ew.clean(re.sub(r"^[^|\[{]*?\|(?!\|)", "", c) if "=" in c.split("|")[0] else c).strip() for c in cells]
            cells = [c for c in cells if c]
            if len(cells) >= 2 and not re.match(r"(actor|cast|role|character)s?$", cells[0], re.I):
                out.append(" as ".join(cells[:2]) + (f" ({'; '.join(cells[2:])})" if len(cells) > 2 else ""))
    src = "list"
    if not out:
        ib = ew.template_params(text, r"infobox\s+film") or {}
        out, src = ew.items(ib.get("starring")), "INFOBOX starring"
    return out, src


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    pc = int(sys.argv[sys.argv.index("--plot") + 1]) if "--plot" in sys.argv else 1100
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 16
    for n in range(lo, hi + 1):
        fid = f"FILM-{n:03d}"
        f = FILMS[fid]
        s, title, text = page(fid)
        print(f"\n== {fid} {f['title']} ({str(f.get('release_date'))[:4]}) {f.get('language','')} | {f.get('role_type')}: "
              f"{f.get('character')} | romance {f.get('romance_presence')} | src {s['source_id'] if s else '-'} {title or ''}")
        print("GIST:", (f.get("role_gist") or "")[:420])
        for r in ROM:
            if r.get("film_id") == fid:
                print(f"PAIR {r['pairing_id']}: {r.get('actress')} as {r.get('actress_character')} | {r.get('relationship_category')} | {r.get('ending')}")
        if not text:
            print("(no English article)")
            continue
        cl, how = cast(text)
        me = [c for c in cl if ACTOR in c.lower() or "sunil shetty" in c.lower()]
        rest = [c for c in cl if c not in me]
        print(f"CAST[{how}, {len(cl)}]:", " | ".join(c[:120] for c in rest[:mx]) + (f" | …+{len(rest)-mx}" if len(rest) > mx else ""))
        if me:
            print("SELF:", me[0][:160])
        pl = ew.clean(sect(text, r"^(plot|synopsis|story|premise|plot summary|storyline|summary)$")).replace("\n", " ")
        print("PLOT:", pl[:pc] if pl else "(no plot section)")
        acc = ew.clean(sect(text, r"accolade|award|recognition|nominat"))
        if acc:
            names = {c.split(" as ")[0].strip() for c in rest[:max(mx, 16)]}
            hits, ctx = [], ""
            for l in acc.split("\n"):
                l = l.strip()
                if l.startswith(";") or re.fullmatch(r"(won|winner|wins|nominated|nominations?)\W*", l, re.I) or (l.endswith(":") and len(l) < 60):
                    ctx = (ctx.split(" > ")[0] + " > " + l.strip(";: ")) if re.match(r"(won|winner|wins|nominat)", l, re.I) else l.strip(";: ")
                elif any(nm and nm.split()[-1] in l for nm in names):
                    hits.append(f"[{ctx}] {l[:140]}")
            if hits:
                print("AWARDS:", " / ".join(hits[:6]))


if __name__ == "__main__":
    main()
