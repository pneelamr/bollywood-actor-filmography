"""Phase 5: sweep the ceremony articles (p5fetch.CEREMONIES) for Suniel Shetty's films and for Shetty himself.
python3 p5sweep.py > OUT     one block per film; each hit gives ceremony, line, best-guess category, cleaned line.

A hit is a line linking the film's own article, or naming the film's display title after a dash ("Sunil Shetty –
Border") in a ceremony whose honoured year is within two years of release, or naming Shetty. The category guess
tracks Filmfare's two-column tables (header row of `!` cells, then one `| valign` cell per column) and otherwise
falls back to the nearest heading; read win/nomination from the markup printed, never from the guess."""
import re, urllib.parse
from collections import defaultdict
from common import W, ew, FILMS, film_title
from p5fetch import CEREMONIES

BASE = {"FF": 1954, "NFA": 1952, "FFS": 1953, "FFM": 2015}
LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")


def clean(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s)
    s = re.sub(r"\{\{(?:small|nowrap)\|([^{}]*)\}\}", r"\1", s)
    s = LINK.sub(lambda m: m.group(2) or m.group(1), s)
    s = re.sub(r'style="[^"]*"\s*\|?|valign="?top"?\s*\|?|rowspan="?\d+"?\s*\|?|colspan="?\d+"?\s*\|?', "", s)
    return re.sub(r"\s+", " ", s).strip()[:260]


def norm(t):
    return urllib.parse.unquote(t).replace("_", " ").strip().lower()


def main():
    films = {}
    for fid, f in FILMS.items():
        t = film_title(fid)
        films[fid] = (norm(t) if t else None, f["title"].lower(), int(str(f.get("release_date"))[:4]))
    out = defaultdict(list)
    for kind, n, title in CEREMONIES:
        t, text = ew.ensure_page(W, title)
        if not text:
            continue
        honoured = BASE[kind] + n if kind != "FFS" else None
        lines = text.split("\n")
        heads, col, head, award, prev = [], -1, "", "", ""
        for i, ln in enumerate(lines):
            if re.match(r"^=+[^=]", ln):
                head, heads, col = clean(ln.strip("= ")), [], -1
            elif ln.startswith("|-"):
                col = -1
            elif ln.startswith("!"):
                if not prev.startswith("!"):
                    heads = []
                heads += [clean(c) for c in re.split(r"!!|\|\|", ln.lstrip("!")) if clean(c)]
                col = -1
            elif ln.startswith("|") and not ln.startswith(("|}", "|+")):
                col += 1 + ln.count("||")
            m = re.search(r"\[\[((?:National Film )?Award for [^\]|]*|[^\]|]*(?:Golden|Silver) Lotus[^\]|]*|Nargis Dutt Award[^\]|]*|Indira Gandhi Award[^\]|]*|Nargis Dutt[^\]|]*)", ln)
            if m:
                award = m.group(1)
            prev = ln or prev
            targets = {norm(m.group(1)) for m in LINK.finditer(ln)}
            cat = award if kind == "NFA" and award else heads[col] if 0 <= col < len(heads) else head
            low = clean(ln).lower()
            for fid, (art, disp, yr) in films.items():
                hit = art and art in targets
                if not hit and honoured and abs(honoured - yr) <= 2 and len(disp) > 3:
                    hit = re.search(r"([–-]\s*'*\s*|''\s*)" + re.escape(disp) + r"(\s*''|\s+as\b|\b(?![ \w]))", low) is not None
                if hit:
                    out[fid].append(f"  [{kind} {n}] L{i+1} <{cat[:60]}> {clean(ln)}")
            if re.search(r"Sh?etty", ln) and re.search(r"Suniel|Sunil", ln):
                out["SHETTY"].append(f"  [{kind} {n}] L{i+1} <{cat[:60]}> {clean(ln)}")
    for fid in sorted(out, key=lambda k: (k != "SHETTY", k)):
        f = FILMS.get(fid)
        print(f"== {fid} {f['title'] + ' (' + str(f.get('release_date'))[:4] + ')' if f else ''} [{len(out[fid])}]")
        print("\n".join(out[fid]))


if __name__ == "__main__":
    main()
