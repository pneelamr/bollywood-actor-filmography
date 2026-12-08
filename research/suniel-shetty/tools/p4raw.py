"""Raw accolade lines (award headers, categories, recipients, result templates): python3 p4raw.py FID ..."""
import re, sys
from p4x import page, sect
for n in sys.argv[1:]:
    fid = f"FILM-{int(n):03d}"
    _, _, x = page(fid)
    b = sect(x, r"accolade|award|recognition|nominat")
    b = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|\{\{efn.*?\}\}", "", b, flags=re.S)
    b = re.sub(r'(style|scope|class|align)="[^"]*"\s*\|?|\{\{sort\|[^|]*\|', "", b)
    b = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", b).replace("[[", "").replace("]]", "")
    out = [l.strip() for l in b.split("\n") if l.strip() and not l.strip().startswith(("{|", "|}", "! Award", "!Award")) and l.strip() not in ("|-", "|")]
    print(f"== {fid}: " + " ¦ ".join(out)[:1600])
