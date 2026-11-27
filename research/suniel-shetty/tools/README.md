# Suniel Shetty phase-3 tooling

Batch scripts for the collaborator phase. They read `research/suniel-shetty/*.json` and the skill's
`extract_wiki.py`; downloads, search results and batch outputs go to the work directory
(`$P3_WORK`, default `~/.cache/filmography/suniel-shetty-p3`), which is kept out of Google Drive sync.
Run from this folder with `PYTHONDONTWRITEBYTECODE=1`.

One batch of 45 roster entries, `LO`–`HI`, first source number `N`:

1. `python3 prep.py LO HI` — films, wikilink targets and prior-workbook rows per person.
2. `python3 fetchp.py LO HI [PID=Title ...|PID=-]` — resolve articles; check each short description for the right person.
3. `python3 -u wsearch.py 'PID=insource:"Name"' ... > ws_LO_HI.txt` for article-less names (run in the background; use the hyphen form of en-dash names).
4. `python3 digest.py LO HI`, `python3 inpage.py PID[:term] ...` — compact extracts for writing.
5. Write the hand rows (`b7a.py` article rows, `b7b.py` search and credit-only rows, `b7.py` combining them in source order are the template).
6. `python3 build5.py b7 LO HI N`, then `python3 claimcheck.py b7` (build5's own row-claim check misfires on names with initials).
7. From the project root: `merge_batch.py --sources` first, then `merge_collaborators.py`, then `build_workbook.py validate`.
