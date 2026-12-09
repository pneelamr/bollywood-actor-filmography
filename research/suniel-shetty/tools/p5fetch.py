"""Phase 5: fetch the ceremony articles the awards sweep reads, serially (Wikipedia 429s parallel fetchers).
python3 p5fetch.py            -> prints one line per title: ok / missing
The ceremony list lives here so p5sweep.py can import it."""
import time
from common import W, ew


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


# Filmfare 38th (1993, for 1992 films) .. 71st; National 40th (1992 films) .. 72nd
CEREMONIES = ([("FF", n, f"{ordinal(n)} Filmfare Awards") for n in range(38, 72)]
              + [("NFA", n, f"{ordinal(n)} National Film Awards") for n in range(40, 73)]
              + [("FFS", n, f"{ordinal(n)} Filmfare Awards South") for n in (49, 50, 54, 61, 66, 67, 68, 69, 70)]
              + [("FFM", n, f"{ordinal(n)} Filmfare Awards Marathi") for n in (3, 4, 5)])

if __name__ == "__main__":
    for kind, n, title in CEREMONIES:
        cached = ew.page_file(W, title).exists()
        t, text = ew.ensure_page(W, title)
        print(kind, n, "ok" if text else "MISSING", t if t != title else "", len(text or ""))
        if not cached:
            time.sleep(0.7)
