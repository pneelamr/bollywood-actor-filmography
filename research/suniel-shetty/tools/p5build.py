"""Phase 5: build awards.json and the award source rows from a hand module of A(...) rows.
python3 p5build.py MOD [--dry-run]      MOD is a module in the work directory defining ROWS (e.g. p5_awards)

Rows cite placeholders, never hand-numbered sources: FILM (the film's own Wikipedia source), SS (Shetty's article,
SOURCE-425), a ceremony key such as FF:43 / NFA:45 (added automatically from the row's ceremony), a list-article
key such as L:Action, BH (Bollywood Hungama's archived awards page) or TOI (The Times of India, Red Alert). New
source rows are numbered after the last existing one in order of first use, and get film_ids back-links from the
award rows that cite them. Award IDs follow Film ID order, rows within a film in the order written."""
import importlib, json, sys
from common import R, FILMS, SOURCES, film_src

ACCESS = "2026-12-08"
WIKI = "https://en.wikipedia.org/wiki/"


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


CER = {}
for n, (y, d) in {39: (1994, "in 1994"), 40: (1995, "on 25 February 1995"), 43: (1998, "on 31 January 1998"),
                  45: (2000, "on 13 February 2000"), 46: (2001, "on 17 February 2001"), 47: (2002, "on 16 February 2002"),
                  48: (2003, "on 21 February 2003"), 49: (2004, "on 20 February 2004"), 50: (2005, "on 26 February 2005"),
                  51: (2006, "on 25 February 2006"), 52: (2007, "on 17 February 2007"), 53: (2008, "on 16 February 2008")}.items():
    CER[f"FF:{n}"] = ("Filmfare Awards", y, f"{ordinal(n)} Filmfare Awards, held {d}, for Hindi films of {y - 1}.", f"{ordinal(n)} Filmfare Awards")
for n, (y, d, fy) in {45: (1998, "10 July 1998", 1997), 46: (2000, "15 February 2000", 1998), 48: (2001, "12 December 2001", 2000),
                      52: (2005, "21 October 2005", 2004), 53: (2007, "14 September 2007", 2005), 55: (2009, "21 October 2009", 2007),
                      60: (2013, "3 May 2013", 2012), 67: (2021, "25 October 2021", 2019)}.items():
    CER[f"NFA:{n}"] = ("National Film Awards", y, f"{ordinal(n)} National Film Awards, presented {d}, for films certified in {fy}.", f"{ordinal(n)} National Film Awards")
CER.update({
    "FFS:61": ("Filmfare Awards South", 2014, "61st Filmfare Awards South, held 12 July 2014, for South Indian films of 2013.", "61st Filmfare Awards South"),
    "FFS:67": ("Filmfare Awards South", 2022, "67th Filmfare Awards South, held 9 October 2022, for South Indian films of 2020 and 2021.", "67th Filmfare Awards South"),
    "IIFA:2": ("IIFA Awards", 2001, "2nd IIFA Awards, held 16 June 2001, for films of 2000.", "2nd IIFA Awards"),
    "IIFA:5": ("IIFA Awards", 2004, "5th IIFA Awards, held 22 May 2004, for films of 2003.", "5th IIFA Awards"),
    "IIFA:6": ("IIFA Awards", 2005, "6th IIFA Awards, held 11 June 2005, for films of 2004.", "6th IIFA Awards"),
    "ZEE:1998": ("Zee Cine Awards", 1998, "1st Zee Cine Awards, held 14 March 1998, for films of 1997.", "1998 Zee Cine Awards"),
    "ZEE:2000": ("Zee Cine Awards", 2000, "3rd Zee Cine Awards, held 11 March 2000, for films of 1999.", "2000 Zee Cine Awards"),
    "SCR:4": ("Screen Awards", 1998, "4th Screen Awards, held 17 January 1998, for films of 1997.", "4th Screen Awards"),
    "SCR:7": ("Screen Awards", 2001, "7th Screen Awards, held 20 January 2001, for films of 2000.", "7th Screen Awards"),
    "SIIMA:9": ("South Indian International Movie Awards", 2021, "9th SIIMA, held 18–19 September 2021, for South Indian films of 2019 and 2020.", "9th South Indian International Movie Awards"),
    "GIFA:2005": ("Global Indian Film Awards", 2005, "Global Indian Film Awards, 2005, the first edition.", "Global Indian Film Awards"),
    # no ceremony article: the film's own article (or the named sources) carry these
    "ZEE:2001": ("Zee Cine Awards", 2001, "4th Zee Cine Awards, held 3 March 2001, for films of 2000.", None),
    "ZEE:2005": ("Zee Cine Awards", 2005, "Zee Cine Awards 2005, for films of 2004.", None),
    "ZEE:2008": ("Zee Cine Awards", 2008, "Zee Cine Awards 2008, held 26 April 2008, for films of 2007.", None),
    "IIFA:2008": ("IIFA Awards", 2008, "9th IIFA Awards, held 6–8 June 2008, for films of 2007.", None),
    "SCR:2008": ("Screen Awards", 2008, "14th Screen Awards, held 23 January 2008, for films of 2007.", None),
    "SCR:2013": ("Screen Awards", 2013, "19th Screen Awards, 2013, for films of 2012.", None),
    "STAR:2008": ("Stardust Awards", 2008, "Stardust Awards, held 26 January 2008.", None),
    "STAR:2011": ("Stardust Awards", 2011, "Stardust Awards, 2011.", None),
    "APSA:2008": ("Asia Pacific Screen Awards", 2008, "2nd Asia Pacific Screen Awards, held 11 November 2008.", None),
    "CAAM:2008": ("CAAMFest", 2008, "San Francisco International Asian American Film Festival (CAAMFest), 13–23 March 2008; a festival prize to the film.", None),
    "NIFFF:2008": ("Neuchâtel International Fantastic Film Festival", 2008, "Neuchâtel International Fantastic Film Festival, 1–6 July 2008; a festival prize to the film.", None),
    "STUT:2009": ("Indian Film Festival Stuttgart", 2009, "Bollywood and Beyond, Stuttgart, 2009, where the film premiered on 19 July 2009; a festival prize to the film.", None),
    "SAIFF:2009": ("South Asian International Film Festival", 2009, "South Asian International Film Festival, 2009.", None),
    "FICCI:2012": ("FICCI BAF Awards", 2012, "FICCI BAF Awards 2012, for animation, visual effects and gaming.", None),
    "AXN": ("AXN Action Awards", None, "AXN Action Awards.", None),
})

LISTS = {"L:Action": "Filmfare Award for Best Action", "L:Sound": "Filmfare Award for Best Sound Design",
         "L:Dialogue": "Filmfare Award for Best Dialogue", "L:BGS": "Filmfare Award for Best Background Score",
         "L:IIFASA": "IIFA Award for Best Supporting Actor",
         "L:ZeeSA": "Zee Cine Award for Best Actor in a Supporting Role – Male"}
EXTERNAL = {
    "BH": {"title": "Sunil Shetty: Awards & Nominations", "publisher": "Bollywood Hungama (IndiaFM)",
           "url": "https://web.archive.org/web/20080430160452/http://www.indiafm.com/celebrities/awards/11730/index.html",
           "claims": "Lists Shetty's Filmfare Award for Best Performance in a Negative Role for Dhadkan and his Filmfare nominations for Dilwale, Border and Refugee (Best Supporting Actor) and Main Hoon Na (Best Performance in a Negative Role), each dated by film year.",
           "source_type": "Entertainment website", "reliability": "B",
           "notes": "Wayback Machine copy of 30 April 2008; the page Shetty's Wikipedia article cites for its accolades. It lists Filmfare results only."},
    "TOI": {"title": "Suniel wins award for Red Alert", "publisher": "The Times of India", "author": "Meena Iyer",
            "publication_date": "2009-11-10",
            "url": "http://timesofindia.indiatimes.com/entertainment/bollywood/news-interviews/Suniel-wins-award-for-Red-Alert/iplarticleshow/5211789.cms",
            "claims": "Shetty won the Best Actor award at the South Asian International Film Festival in New York for Red Alert: The War Within; the film premiered at Stuttgart and won the Director's Vision Award there.",
            "source_type": "Newspaper", "reliability": "B",
            "notes": "Names Shetty's character Siaram Kavalsingh, against Narasimha in the film's Wikipedia article."},
}


def A(fid, cer, category, recipient, rtype, result, note="", src=(), conf=None, comp="Competitive", f=1):
    if isinstance(note, tuple):  # A(..., result, ("L:BGS",)) with no note
        note, src = "", note
    org, year, prefix, art = CER[cer]
    ph = (["FILM"] if f else []) + ([cer] if art else []) + list(src)
    row = {"film_id": f"FILM-{fid:03d}", "ceremony_year": year, "organization": org, "category": category,
           "recipient": recipient, "recipient_type": rtype, "result": result, "competitive": comp,
           "notes": (prefix + " " + note).strip(), "_ph": list(dict.fromkeys(ph)),
           "confidence": conf or ("High" if f and art else "Medium")}
    if year is None:
        del row["ceremony_year"]
    return row


def main():
    mod, dry = sys.argv[1], "--dry-run" in sys.argv
    rows = importlib.import_module(mod).ROWS
    order = {fid: i for i, fid in enumerate(FILMS)}
    rows = sorted(enumerate(rows), key=lambda t: (order[t[1]["film_id"]], t[0]))
    nxt = max(int(s["source_id"][7:]) for s in SOURCES) + 1
    new, ids, out = {}, {}, []
    for k, (_, r) in enumerate(rows, 1):
        sids = []
        for p in r.pop("_ph"):
            if p == "FILM":
                sids.append(film_src(r["film_id"])["source_id"])
            elif p == "SS":
                sids.append("SOURCE-425")
            else:
                if p not in ids:
                    ids[p] = f"SOURCE-{nxt:03d}"
                    nxt += 1
                    if p in EXTERNAL:
                        new[p] = dict(EXTERNAL[p])
                    else:
                        title = LISTS.get(p) or CER[p][3]
                        kind = "the category's list of winners and nominees" if p in LISTS else "the ceremony's winners and nominees"
                        new[p] = {"title": title, "publisher": "Wikipedia", "url": WIKI + title.replace(" ", "_"),
                                  "claims": f"Gives {kind}; used to confirm the category, recipient, result and year of the award rows that cite it.",
                                  "source_type": "Reference encyclopedia", "reliability": "C", "notes": "Downloaded as raw wikitext."}
                sids.append(ids[p])
        r = {"award_id": f"AWARD-{k:03d}", **r, "source_ids": sids}
        r = {key: r[key] for key in ["award_id", "film_id", "ceremony_year", "organization", "category", "recipient", "recipient_type",
                                     "result", "competitive", "notes", "source_ids", "confidence"] if key in r}
        out.append(r)
    back = {}
    for r in out:
        for s in r["source_ids"]:
            back.setdefault(s, set()).add(r["film_id"])
    srcs = list(SOURCES)
    for p, sid in ids.items():
        row = {"source_id": sid, "film_ids": sorted(back[sid]), **new[p], "access_date": ACCESS}
        srcs.append(row)
    ss = next(s for s in srcs if s["source_id"] == "SOURCE-425")
    tag = " Its Accolades section lists Shetty's own award wins and nominations"
    if tag not in ss["claims"]:
        ss["claims"] += tag + " (Filmfare, IIFA, Zee Cine, Screen, Global Indian Film Awards, Stardust and SIIMA)."
    ss["film_ids"] = sorted(set(ss.get("film_ids") or []) | back.get("SOURCE-425", set()))
    from collections import Counter
    print(len(out), "awards;", len(ids), "new sources", f"{min(ids.values())}–{max(ids.values())}")
    print(Counter(r["result"] for r in out), Counter(r["confidence"] for r in out))
    print(Counter(r["organization"] for r in out).most_common())
    mine = [r for r in out if r["recipient"] == "Suniel Shetty"]
    print("Shetty:", len(mine), Counter(r["result"] for r in mine))
    if not dry:
        (R / "awards.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
        (R / "sources.json").write_text(json.dumps(srcs, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
