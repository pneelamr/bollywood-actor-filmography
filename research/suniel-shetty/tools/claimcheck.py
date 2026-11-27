"""claimcheck.py HANDMODULE -> checks every 'X, Y and Z have rows of their own' list against the roster.
Sentence boundary = '. ' after a lowercase letter, digit, quote or paren, so initials (K. Bhagyaraj, A. K. Abdul) are not split;
build5.py's own check gives false positives on those."""
import re, sys, importlib
from common import *
M = importlib.import_module(sys.argv[1]); rn = {r["name"].lower() for r in ROSTER}; bad = 0
for pid, h in M.H.items():
    for txt in (h["bio"], h["rel"], h["cb"]):
        for m in re.finditer(r"ha(?:ve|s) (?:rows?|a row) of (?:their|its|his|her) own", txt):
            pre = txt[:m.start()]; cut = [x.end() for x in re.finditer(r"(?<=[a-z0-9\)'’!])\.\s", pre)]
            for n in re.split(r",\s*|\s+and\s+", (pre[cut[-1]:] if cut else pre).strip()):
                if n.strip() and n.strip().lower() not in rn: print(pid, "NOT IN ROSTER:", repr(n.strip())); bad += 1
print("claimcheck:", bad, "bad")
