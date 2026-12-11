---
name: bollywood-actor-filmography
description: Research a male Bollywood actor’s complete released acting filmography and create a seven-sheet Excel workbook focused on his roles, romantic pairings, relationship dynamics, collaborators, ensemble casts, commercial performance, awards, and sources. Use for complete career studies or updates to an existing actor-filmography workbook.
metadata:
  short-description: Build a Bollywood actor filmography workbook
---

# Bollywood Actor Filmography

Create or update a professionally formatted `.xlsx` workbook examining a selected male Bollywood actor’s complete released acting filmography.

Record the research as JSON files and generate the workbook with the bundled build script. Never hand-edit the `.xlsx`; change the JSON and rebuild.

## Build tooling

The script is `scripts/build_workbook.py` in this skill's directory. Run it with the interpreter that has openpyxl installed:

```bash
PY=~/.venvs/filmography/bin/python
SCRIPT=.claude/skills/bollywood-actor-filmography/scripts/build_workbook.py
$PY $SCRIPT init research/<actor-slug> --actor "<Actor Name>" --cutoff YYYY-MM-DD
$PY $SCRIPT schema films            # JSON keys, types and allowed values for one sheet
$PY $SCRIPT validate research/<actor-slug>
$PY $SCRIPT build research/<actor-slug> -o "<Actor Name> Filmography.xlsx"
```

`scripts/extract_wiki.py` (standard library only) fills the mechanical fields from Wikipedia raw wikitext and prints tight extracts for the hand-written ones. `WORK` is a scratchpad directory:

```bash
EX=.claude/skills/bollywood-actor-filmography/scripts/extract_wiki.py
CFG=research/<actor-slug>/extract_config.json
$PY $EX table WORK --page "<Actor Name> filmography"   # acting-credits table -> WORK/table.json
$PY $EX fetch WORK                                     # every linked film article -> WORK/wt/
$PY $EX films WORK research/<actor-slug> --actor "<Actor Name>" --config $CFG
$PY $EX plot WORK research/<actor-slug> --ids FILM-001-FILM-030          # also: cast, reviews, boxoffice
$PY $EX reviews WORK research/<actor-slug> --ids FILM-001-FILM-030 --terms "<Surname>;chemistry"
```

* `extract_config.json` records scope decisions keyed by `Title|Year` as the table gives them: `exclude` (with reasons), `retarget`, `overrides`, `notes`, `extra_sources` and `add`. Keep it so `films` can be re-run when a new film is released. An `add` row is a film the table omits, so it is cited only by its own article and its `extra_sources`, never by the filmography page, and its notes are labelled as scope-config notes.
* `retarget` maps a row to the correct article title, or to `null` when the table links the wrong page and no article exists. Pass `--config` to both `fetch` and `films`. Do not emulate it with `exclude` plus `add`: `exclude` also drops an added row that has the same `Title|Year`.
* Check every resolved article before trusting its fields. Filmography tables have linked a person's biography, a song section of a different film, and a franchise page that carries a plain `{{Infobox film}}` with the right year. Flag titles containing "series" or "franchise", released fields holding more than one date, missing film infoboxes, and gaps of more than one year between the table and the article. Then search for film articles naming the actor that the table does not link (`hastemplate:"Infobox film" "<Name>"`).
* `films` numbers Film IDs chronologically on a first run, keeps existing IDs and values on later runs, and replaces mechanical values only with `--overwrite`.
* It sets `role_type` only for narration, voice, self, cameo and special appearances; lead, co-lead, supporting and antagonist are decided by hand. Lyricists come partly from prose and need a check.
* The extract commands find each film's article through its Wikipedia source row and download it again when `WORK` is new.

### Batch and research scripts

Six more scripts in `scripts/` carry the per-phase batch workflow. The merge scripts take the research directory first, upsert by ID, are idempotent, and accept `--dry-run`, so a batch can be checked before it is applied. Run them from the project root: `webtext.py` resolves the skill path relatively.

```bash
S=.claude/skills/bollywood-actor-filmography/scripts
R=research/<actor-slug>
$PY $S/merge_batch.py $R --sources S.json --films A.json B.json --romances R1.json [--dry-run]
$PY $S/merge_collaborators.py $R $R/collaborator_roster.json C1.json [--layer] [--dry-run]
$PY $S/merge_cast.py $R CAST1.json --actor "<Actor Name>" [--dry-run]
$PY $S/fetch_people.py $R/collaborator_roster.json WORK/people 46 90 [--titles extra.json]
$PY $S/webtext.py WORK $R spec.json
$PY $S/people_store.py match $R [--write] [--link PERSON-001=COLLAB-0001 ...]
$PY $S/people_store.py prefill $R PERSON-001 PERSON-045 -o P1.json [--dry-run]
$PY $S/people_store.py sync $R [--adopt] [--dry-run]
```

* **`merge_batch.py`** (phase 2) upserts films, romances and sources. Films files map `film_id` to fields, with three special keys: `add_sources` merges into `source_ids`, `notes_add` appends to `research_notes`, and `overwrite` lists the keys allowed to replace a non-empty existing value. Source rows get `film_ids` and `pairing_ids` back-links for every reference automatically.
* **`merge_collaborators.py`** (phase 3) upserts collaborator rows, checks `person_id`, name and `film_ids` against the frozen roster and reports drift, leaves `collaboration_count` for the build to derive, and fills `collaboration_film_ids` from the roster when a row omits it. It does not touch `sources.json`: the Sources sheet has no person column, so there is no reverse back-link to write. With `--layer`, rows for the same `person_id` in several input files are combined key by key, later files winning and `source_ids` accumulating, so hand-written rows can be laid over a `people_store.py prefill` file.
* **`merge_cast.py`** (phase 4) upserts ensemble rows, checks both controlled vocabularies, drops the derived `film` and `release_year`, and warns when a row names the selected actor himself. That last check takes the name from the research directory's `meta.json`, so it is correct for any actor; `--actor` overrides it, and the check is skipped with no false positives if neither is available.
* **`fetch_people.py`** (phase 3) fetches roster entries `PERSON-<START>` to `PERSON-<END>` as raw wikitext into `OUTDIR/<person_id>.txt` and follows one `#REDIRECT`. `--titles` maps a `person_id` to an explicit Wikipedia title when the article title differs from the credit. **A missing article returns a ~1929-byte HTML error page rather than an empty body**, so never trust the script's own found/missing report: reject anything starting with `<!DOCTYPE` or containing "Wikimedia Error", then read each article's short description to confirm it describes the right person in the right profession. Well-formed articles about the wrong person pass every size and keyword check.
* **`webtext.py`** fetches cited non-Wikipedia pages and keeps only the paragraphs matching given terms. Each row of `spec.json` is `{"film": "FILM-001", "domain": "rediff.com", "terms": ["<Surname>", "chemistry"], "cap": 1500, "url": "..."}`. `domain` is required even when `url` is given; without `url` it takes the first `|url=` in the film's cached wikitext containing `domain`, and `cap` defaults to 1500.
  * It reads only `<p>`, `<li>`, `<h1>` and `<h2>` text longer than 40 characters, so Blogger post bodies (`div.post-body`, which separates lines with `<br>`) come back empty and must be extracted directly.
  * It caches pages to `WORK/html/<md5>.html` and **returns an empty string with no error when `WORK/html/` does not exist**. Create that directory when reusing a previous session's scratchpad, or every fetch silently yields nothing.

### Shared collaborator store

`research/_people/people.json` keeps one record per collaborator across every actor researched in the project, so a director or composer researched for one actor is not researched again for the next. Each record (`COLLAB-0001`) holds the facts that do not depend on the actor: `birth_year`, `death_year`, `years_active`, `industry`, `career_background`, `debut`, `major_works`, `recurring_themes`, `creative_style`, `major_awards` and `historical_importance`. It also holds the person's own sources and an `appearances` list linking it to each actor's `PERSON` row. The function, the relationship with the actor, the most important collaboration, the Extended Biography and the confidence grade stay per actor. The biography cannot be shared, because most biographies are written around the actor.

The store is optional. Each actor's research directory stays self-contained, and `build_workbook.py` never reads the store, so a project without `research/_people/` works exactly as before. The store never changes an actor's files except through `prefill`, which adds source rows to that actor's `sources.json`.

In phase 3, after freezing the roster:

1. `people_store.py match $R` lists the roster entries with exactly one store record of the same name, alias or Wikipedia title, and the "possible" matches (spelling variants, initials, banners named after people). Check the printed functions and years, confirm each true possible match with `--link PERSON-xxx=COLLAB-xxxx`, then rerun with `--write` to add `store_id` to the matched roster entries.
2. For each batch, `people_store.py prefill $R PERSON-LO PERSON-HI -o P.json` writes rows holding the store's shared fields for the matched people. It copies the supporting source rows into `sources.json` under new `SOURCE` ids, reusing any existing row with the same URL (a percent-encoded link and its plain form count as one). It prints, for each person, the shared fields the store lacks or holds only in wording about another actor. Those fields are written by hand along with the per-actor ones.
3. Write the hand rows (per-actor fields, plus the full row for people not in the store) and merge with `merge_collaborators.py $R $R/collaborator_roster.json P.json H.json --layer`.
4. After the last batch, `people_store.py sync $R` links the actor's rows into the store and creates records for the new people. If a hand row changed a shared fact, keep the store's value unless the new research is better sourced; `--adopt` takes the actor's values instead.

Identity follows the Wikipedia article only when a cited article's title matches the name: the same words, the name contained in the title, or initials ("S. D. Burman" = "Sachin Dev Burman"). Otherwise identity follows the normalised name and the known aliases. A banner citing its founder's article never merges with the founder. Spelling variants proven by a source go in `identity.json` under `same` with the evidence, and unproven ones under `possible`, where they are added to each record's `review` list. Differing birth years, death years and years active are recorded under `conflicts`. Text written about one actor (for example "With Kapoor: …") is listed under `actor_specific` and never prefilled. `people_store.py seed research` rebuilds the store from every actor's `collaborators.json`, keeping existing `COLLAB` ids, and `people_store.py report --review` lists everything flagged.

The collaborator roster, `research/<actor-slug>/collaborator_roster.json`, is load-bearing rather than a scratch file: `PERSON` ids are frozen against it, and any data fix that changes a collaborator's film count reorders the whole list and invalidates every id. Apply data fixes before freezing the roster, never after, and key any article cache by name slug rather than by `person_id`.

Research files, one directory per actor:

* `meta.json`: `actor`, `research_cutoff`, `scope_note`, and `career_phases` (a list of objects with `phase`, `start_year`, `end_year`, `summary`)
* `films.json`, `romances.json`, `collaborators.json`, `ensemble_cast.json`, `awards.json`, `sources.json`: JSON arrays with one object per row, using the keys printed by `schema`
* `unreleased.json` (optional): unreleased or abandoned films, only when the user asks for them; IDs `UNREL-001`; no commercial figures
* `collaborator_roster.json` (phase 3): the frozen collaborator list that fixes the `PERSON` ids and their film counts, read by `merge_collaborators.py` and `fetch_people.py`
* `research/_people/` (optional, shared by every actor): `people.json`, the shared collaborator store, and `identity.json`, the spelling-variant decisions; see **Shared collaborator store**

Data conventions:

* Omit a key or use `null` when a value is unknown. Never write placeholders such as "N/A" or "TBD".
* Separate multiple values with `; ` or use a JSON array (Source IDs, Film IDs, names, opposition sources).
* Scores are numbers from 0 to 10. Years are numbers. Dates are `YYYY-MM-DD`, or `YYYY-MM` / `YYYY` when only that is known.
* Money is a number in the unit named in `currency` (for example `"currency": "INR crore"`), or text for a range or disputed figure (`"₹60–65 crore"`).
* Leave derived values blank: `film`, `release_year` and the actor's character in linked sheets, `release_year` and `decade` in `Films`, and `collaboration_count` are filled from the other data.

The script produces the sheet order, headers, number formats, frozen panes, filters, data validation, score colour scales, hyperlinks, row heights, chronological sorting, and the Overview formulas and charts. It checks IDs, cross-sheet references, controlled vocabularies, score ranges, duplicate films and basic commercial-data consistency. Fix every error and review every warning before delivery.

The project’s central analytical focus is the actor’s romantic screen persona, especially:

* Principal female co-stars
* Nature and development of each romantic relationship
* Pair friction
* External opposition
* Lover-boy characterization
* Romance centrality
* Relationship health
* Female-character agency
* Changes in these patterns across the actor’s career

## Required input

Determine or obtain:

* Actor’s name
* Career cutoff date, if specified
* Whether to include only released films or also unreleased projects
* Whether the request is for a full career, selected period or workbook update

If the user names only the actor, default to all released feature-film acting appearances through the current date.

Do not ask for details that can be reasonably inferred.

## Filmography scope

Include released feature films in which the actor has:

* A lead role
* A co-lead or ensemble-lead role
* A supporting role
* An antagonistic role
* An extended special appearance
* A cameo
* A performance as himself
* A voice role or narration
* A child-actor role
* A role in a language other than Hindi
* A role in one segment of an anthology

Identify the role type explicitly.

Exclude by default:

* Television programs
* Advertisements
* Standalone music videos
* Documentaries featuring only interview footage
* Films produced or directed by the actor in which he does not act
* Announced projects that have not been released
* Unverified rumored appearances

Record significant unreleased or abandoned films in a clearly marked section at the bottom of the `Films` sheet only when the user requests them. Never mix their commercial figures with released films.

Use theatrical release year as the primary year. Preserve alternate or disputed dates in a note.

## Workbook contract

Create exactly these seven sheets, in this order:

1. `Overview`
2. `Films`
3. `Romances`
4. `Collaborators`
5. `Ensemble Cast`
6. `Awards`
7. `Sources`

Use stable IDs to connect sheets:

* `FILM-001`
* `PAIR-001`
* `PERSON-001`
* `CAST-001`
* `AWARD-001`
* `SOURCE-001`

One film must have only one master row in `Films`. A film may have multiple rows in `Romances`, `Ensemble Cast`, `Awards`, and `Sources`.

## Sheet 1: Overview

Create a concise career dashboard supported by formulas or calculated source data from the other sheets.

Include:

* Actor
* Career period
* Research cutoff date
* Total released acting films
* Lead and co-lead films
* Supporting roles
* Cameos and special appearances
* Films with central romance
* Films with secondary romance
* Films without meaningful romance
* Distinct principal female co-stars
* Most frequent romantic co-star
* Most frequent director
* Most frequent producer or production banner
* Most frequent music director
* Average pair-friction score
* Average external-opposition score
* Average lover-boy score
* Average romance-centrality score
* Highest-grossing film, using comparable worldwide-gross data
* Major awards total
* Source-confidence summary

Add a compact career-phase analysis, such as:

* Early romantic-hero phase
* Experimental or transitional phase
* Mature lead phase
* Character-actor or prestige phase

Include only useful visualizations. Prefer:

* Lover-boy score by release year
* Actress collaboration frequency
* Pair friction versus external opposition
* Romance centrality by decade

Do not overload the dashboard with decorative charts.

## Sheet 2: Films

Use one row per film.

Required columns:

* Film ID
* Title
* Release Date
* Release Year
* Decade
* Language
* Genre
* Secondary Genre
* Runtime
* Director
* Producer or Producers
* Production Banner
* Writer or Writers
* Source Material or Remake Status
* Song Composer
* Background-Score Composer
* Lyricist
* Actor’s Character
* Alternate Identity or Double Role
* Role Type
* Billing Position
* Character Occupation
* Character Social Background
* Role Gist
* Principal Motivation
* Principal Conflict
* Character Arc
* Moral Alignment
* Character Outcome
* Principal Female Lead or Leads
* Romance Presence
* Romance Centrality Score
* Overall Relationship Classification
* Budget
* Domestic Nett
* Domestic Gross
* Overseas Gross
* Worldwide Gross
* Currency
* Box-Office Verdict
* Annual Box-Office Rank
* Critical Reception Summary
* Recognition or Legacy
* Source IDs
* Confidence Grade
* Research Notes

Keep `Role Gist` to approximately 40–80 words. Describe the actor’s character and arc, not merely the general film plot.

Use these `Role Type` values consistently:

* Lead
* Co-lead
* Ensemble lead
* Supporting
* Antagonist
* Extended special appearance
* Cameo
* Self appearance
* Voice role
* Narrator
* Child role

Use these `Romance Presence` values:

* None
* Implied
* Minor
* Secondary
* Major
* Central

Use these broad relationship classifications when applicable:

* Frictionless idealized romance
* United couple versus external world
* Friendship to love
* Rivals to lovers
* Playful conflict masking attraction
* Genuine incompatibility gradually resolved
* Established relationship
* Marriage under strain
* Relationship damaged by mistrust
* Relationship manipulated by outsiders
* Forbidden love
* Unrequited love
* Love triangle
* Tragic lovers
* Unequal or coercive relationship
* Obsessive pursuit
* Romance subordinate to another genre
* Multiple romantic relationships
* No meaningful romance

## Sheet 3: Romances

This is the project’s primary analytical sheet.

Use one row per meaningful romantic pairing. If the actor has multiple romantic interests in one film, create a separate row for each.

Do not create a pairing row merely because an actress is the highest-billed woman. A narratively meaningful romantic or marital connection must exist.

Required columns:

* Pairing ID
* Film ID
* Film
* Release Year
* Actor’s Character
* Actress
* Actress’s Character
* Actress Role Prominence
* Principal Female Lead
* Relationship Category
* Initial Relationship
* How They Meet
* Who Initiates
* Courtship Pattern
* Emotional Dynamic
* Pair’s Principal Conflict
* Pair Friction Score
* Pair Friction Explanation
* External Opposition Score
* External Opposition Source
* External Opposition Explanation
* Lover-Boy Score
* Lover-Boy Explanation
* Romance Centrality Score
* Relationship Health Score
* Mutuality Score
* Female Agency Score
* Chemistry Score
* Chemistry Explanation
* Playful Banter
* Serious Conflict
* Jealousy or Possessiveness
* Deception or Mistaken Identity
* Separation or Estrangement
* Sacrifice
* Couple Functions as Team
* Romantic Transformation of Actor’s Character
* Transformation of Female Character
* Relationship Outcome
* Marriage or Long-Term Union
* Happy, Tragic or Unresolved Ending
* Major Romantic Songs
* Relationship Analysis
* Contemporary Critical Reading
* Source IDs
* Confidence Grade

Use `Yes`, `No`, `Partial`, `Unclear`, or `Not applicable` consistently for categorical relationship fields.

### Pair friction: 0–10

Measure conflict originating between the partners. Do not count purely external obstacles.

* `0`: Completely aligned; no meaningful interpersonal conflict
* `1–2`: Negligible disagreement or brief hesitation
* `3–4`: Mild personality conflict or temporary misunderstanding
* `5–6`: Recurring arguments, conflicting goals or substantial mistrust
* `7–8`: Strong antagonism, serious rupture or damaging distrust
* `9`: Relationship dominated by hostility, coercion or betrayal
* `10`: Direct enemies or fundamentally destructive relationship

Distinguish playful banter from serious friction.

### External opposition: 0–10

Measure obstacles imposed from outside the couple.

* `0`: No meaningful external obstacle
* `1–2`: Mild inconvenience or disapproval
* `3–4`: Noticeable family, social or circumstantial resistance
* `5–6`: Sustained opposition affecting the relationship
* `7–8`: Severe family, class, social, criminal or political interference
* `9`: Forced separation, persecution or extreme danger
* `10`: External opposition causes or nearly causes death, permanent separation or tragedy

Identify the source:

* Family
* Class
* Caste
* Religion
* Community
* Existing relationship
* Villain
* Crime
* War or politics
* Illness
* Distance
* Fate
* Other

### Actor as lover boy: 0–10

Measure how strongly the role conforms to the lover-boy archetype: a romantic male protagonist whose identity, motivation and appeal are substantially organized around courtship, devotion or sacrifice for love.

* `0`: No romantic identity
* `1–2`: Incidental romantic interest
* `3–4`: Romance is present but another function dominates
* `5–6`: Significant romantic heroism shared with other major functions
* `7–8`: Clearly a romantic hero
* `9`: Romance is the character’s overwhelming motivation
* `10`: Defining pure lover-boy role

Consider:

* Romantic screen time
* Courtship activity
* Emotional openness
* Devotion
* Rebellion or sacrifice for love
* Romantic songs
* Whether the role shaped the actor’s romantic-star image

Do not equate lover-boy score with romance centrality. A film can centre on a relationship while portraying the man as a husband, obsessive pursuer or emotionally unavailable partner rather than a lover boy.

### Additional scores

Use 0–10 for:

* `Romance Centrality`: importance of romance to the film
* `Relationship Health`: consent, respect, trust and emotional safety
* `Mutuality`: comparable emotional participation by both partners
* `Female Agency`: independent goals, choices and narrative consequences
* `Chemistry`: credibility or appeal of the performers’ interaction

Treat chemistry as an interpretive assessment and provide a short explanation.

Evaluate coercion, stalking, possessiveness and deception from both:

1. The film’s intended contemporary framing
2. A modern critical perspective

## Sheet 4: Collaborators

Include directors, principal producers, production banners, song composers and background-score composers. Include major writers when their contribution is particularly important.

Use one row per collaborator or composing team.

Required columns:

* Person ID
* Name
* Profession or Function
* Birth Year
* Death Year
* Years Active
* Industry or Primary Language
* Career Background
* Debut or Early Breakthrough
* Major Works
* Recurring Genres or Themes
* Creative Style
* Major Awards
* Historical Importance
* Relationship with Selected Actor
* Number of Collaborations
* Collaboration Film IDs
* Most Important Collaboration
* Extended Biography
* Source IDs
* Confidence Grade

Write approximately:

* 150–300 words for directors
* 100–250 words for principal producers
* 150–300 words for music directors or composing teams
* 100–200 words for important writers

Do not create long biographies for minor contractual co-producers unless their involvement is historically relevant.

Separate song composers from background-score composers when they differ.

## Sheet 5: Ensemble Cast

Include major actors who materially affect the plot, protagonist, romance or cultural identity of the film.

Use one row per supporting performance.

Required columns:

* Cast ID
* Film ID
* Film
* Release Year
* Actor
* Character
* Cast Function
* Importance Level
* Relationship to Protagonist
* Relationship to Romantic Plot
* Character Gist
* Performance Recognition
* Source IDs

Use these `Cast Function` values where appropriate:

* Co-lead
* Supporting
* Antagonist
* Mentor
* Family
* Friend
* Comic support
* Romantic rival
* Authority figure
* Cameo
* Self appearance

Use `Major`, `Medium`, or `Minor` for importance.

Do not reproduce the complete end credits. Include the meaningful ensemble.

## Sheet 6: Awards

Use one row per award result.

Required columns:

* Award ID
* Film ID
* Film
* Ceremony Year
* Award Organization
* Category
* Recipient
* Recipient Type
* Win or Nomination
* Competitive or Honorary
* Notes
* Source IDs
* Confidence Grade

Cover, where applicable:

* National Film Awards
* Filmfare Awards
* Major critics’ awards
* International festivals
* Academy Award submissions or nominations
* Performance awards
* Direction and writing awards
* Music and playback-singing awards
* Important technical awards

Do not describe a nomination as a win. Keep film-festival selection separate from an award.

Record non-award recognition—cult status, re-releases, major critical lists or social influence—in `Films`, not here.

## Sheet 7: Sources

Use one row per source.

Required columns:

* Source ID
* Film IDs Supported
* Pairing IDs Supported
* Source Title
* Publisher
* Author
* Publication Date
* URL
* Access Date
* Claims Supported
* Source Type
* Reliability Tier
* Notes

Use these reliability tiers:

* `A`: Official credits, government records, award bodies, primary interviews
* `B`: Reputable newspapers, magazines, trade publications or academic sources
* `C`: Established reference databases used with corroboration
* `D`: Fan-maintained or weak secondary sources used only when stronger evidence is unavailable

Use Wikipedia and IMDb for orientation and cross-checking, not as the sole source for disputed commercial, biographical or award claims.

## Commercial-data rules

Never conflate:

* Budget
* Domestic nett
* Domestic gross
* Overseas gross
* Worldwide gross
* Distributor share

Keep the original reported currency and nominal amount.

If sources disagree:

* Preserve the important competing figures in `Research Notes`.
* Use a range when appropriate.
* Explain whether one figure is nett and another is gross.
* Assign a lower confidence grade.
* Do not invent an exact compromise figure.

Use inflation-adjusted values only if requested. Keep them separate from nominal figures and explain the adjustment method.

Use these confidence grades:

* `High`: supported by authoritative or multiple strong sources
* `Medium`: credible but incompletely corroborated
* `Low`: estimated, disputed or supported only by weak sources
* `Unknown`: no reliable data located

## Research workflow

For a new actor:

1. Establish the complete released acting filmography.
2. Reconcile alternate titles, delayed releases, languages and cameo claims.
3. Assign Film IDs chronologically.
4. Research film and role facts.
5. Create separate romance records.
6. Apply the scoring rubrics consistently.
7. Add recurring collaborators and extended biographies.
8. Add meaningful ensemble members.
9. Add awards and commercial information.
10. Populate sources.
11. Run `validate`; fix every error and review every warning.
12. Run `build`. It generates the Overview from the detail data, re-opens the saved workbook for a structural check, and prints the value each Overview formula should produce.
13. openpyxl saves formulas without calculated values. Spreadsheet applications calculate them on open, but file previewers may show those cells blank. When a spreadsheet application or LibreOffice is available, open the workbook for a visual check and confirm the Overview matches the build report.

For a large filmography, use a pilot when the user requests one or when the scoring model has not previously been validated. Select contrasting films:

* Pure romance
* Romantic comedy
* Action or mission-driven film with secondary romance
* Ensemble film
* Film without meaningful romance

After the pilot, continue to the complete filmography unless the user asked to review the pilot first.

### Keeping a run efficient

A full career produces close to 1 MB of research JSON, and cost grows with context size multiplied by the number of steps. Follow these rules:

* **One phase per session.** Plan the phases at the start and tell the user which one the current session covers:
  1. Filmography, Film IDs and mechanical fields.
  2. Films and romances, in batches of about 30 films.
  3. Collaborators.
  4. Ensemble cast.
  5. Awards, sources, `validate` and `build`.

  The files in `research/<actor-slug>/` carry the work between sessions. Start each session by running `validate` instead of re-reading earlier files.
* **Read sources locally.** Download raw wikitext (`https://en.wikipedia.org/w/index.php?title=<Title>&action=raw`) with curl into the scratchpad, one command per batch, and parse it with Python. Use WebFetch only for pages that are not on Wikipedia. Never put the user's personal data, such as an email address, in request headers.
* **Script the mechanical fields.** Fill these with `scripts/extract_wiki.py` (extend it rather than writing one-off parsers) from infoboxes, cast lists and box-office sections:
  * title and release date
  * runtime and language
  * director, producers and banner
  * writers and composers
  * labelled budget and gross figures
  * cast names and characters
  * source rows

  Write only narrative, classification and score fields by hand. Keep guest-composition credits in research notes, not composer columns.
* **Keep extracts tight.**
  * Print at most about 2,500 characters of plot per film.
  * Keep only review sentences that mention the actor, the pairing or chemistry.
  * For cameos and self appearances, keep only the sentences that mention the actor.
  * Never print raw tables, reference markup or full lists. Write large extracts to a file and read them one batch at a time.
* **Keep the full workbook contract.** Do not shorten fields or drop rows to save tokens unless the user asks.

## Analytical standards

Distinguish:

* Pair friction from external opposition
* Romantic pairing from merely having a female co-star
* Lover-boy identity from general romantic involvement
* Actress billing from narrative importance
* Playful hostility from genuine incompatibility
* Film-intended romance from ethically healthy romance
* Actor chemistry from character relationship health
* Commercial success from artistic or cultural recognition
* Production year from theatrical release year
* Fact from interpretation

Do not force romance into films where it is absent.

If a character has a spouse who appears only briefly, record the relationship in `Films`; create a `Romances` row only if the relationship has meaningful narrative or character value.

For multiple heroines or love triangles, create one pairing row per woman and explain the relationships independently.

## Workbook presentation

Create a professional research workbook with:

* Frozen header rows
* Filters on all data tables
* Wrapped text for narrative fields
* Appropriate column widths
* Consistent number formats
* Distinct formatting for facts, scores and interpretive analysis
* Conditional formatting for 0–10 scores
* Hyperlinked source URLs
* Chronological sorting in `Films`
* Clear data validation for repeated categories
* No clipped headings or narrative cells
* No merged cells inside data tables

Use formulas for Overview metrics where practical. Ensure formulas contain no obvious errors.

Keep the workbook readable. Extended prose belongs in designated narrative columns rather than being repeated across multiple sheets.

## Final validation

Before delivery, verify:

* Every released acting film is represented once in `Films`.
* Each meaningful romantic interest has a separate `Romances` row.
* Films without romance are not given artificial pairing records.
* Pair friction excludes purely external conflict.
* Lover-boy scores follow the same standard across decades.
* Major collaborators have biographies.
* Major supporting actors are included without dumping full credits.
* Budget and gross measures are correctly labeled.
* Disputed data has confidence grades and notes.
* Award wins and nominations are distinguished.
* Source IDs resolve correctly.
* Overview figures reconcile with the detail sheets.
* Important formulas calculate correctly.
* The workbook passes visual inspection.

Deliver the final `.xlsx` workbook with a short summary of its scope, important limitations and the most significant preliminary pattern found.
