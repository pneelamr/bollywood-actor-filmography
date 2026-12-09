# Shared collaborator store

- `people.json`: one record (`COLLAB-0001` …) per collaborator across every actor in `research/`. Each record holds the shared facts, the person's own sources, and `appearances` linking it to each actor's `PERSON` row.
- `identity.json`: spelling variants proven to be one person (`same`, with the evidence), and unproven candidates (`possible`).

The store was seeded on 2026-12-08 from six actors' `collaborators.json`: 2,450 rows became 1,754 records, and 440 of them appear for two or more actors. The actors' own research files and workbooks were not changed.

`.claude/skills/bollywood-actor-filmography/scripts/people_store.py` maintains the store; its docstring and the skill's "Shared collaborator store" section give the workflow. `people_store.py report --review` lists the open items: years-active conflicts, title variants and possible matches.
