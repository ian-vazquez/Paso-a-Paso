# Data format (locked after Checkpoint 1)

Every entry in `data/scholarships.json` follows this shape. **Unknown = `null`. Never guess.** The UI shows null values as "Not listed — check source" / "No especificado — consulta la fuente".

```json
{
  "id": "mcdonalds-el-paso-2026",
  "name": "McDonald's El Paso Scholarships",
  "sponsor": "McDonald's El Paso",
  "amount_min": null,
  "amount_max": null,
  "amount_display": { "en": "Varies; up to $100,000 total across 18 students", "es": "..." },
  "renewable": null,
  "deadline": "2026-03-13",
  "cycle_status": "closed_reopens",
  "opens_month": null,
  "categories": ["need_based", "regional"],
  "grade_levels": ["hs_senior"],
  "residency": "el_paso_county",
  "districts": [],
  "schools": [],
  "eligible_institutions": ["UTEP", "EPCC"],
  "degree_types": ["associate", "bachelor"],
  "gpa_min": 2.7,
  "fields_of_study": [],
  "demographics": [],
  "requirements": {
    "essay_required": null,
    "recs_needed": null,
    "fafsa_required": null,
    "accepts_tasfa": null,
    "citizenship_required": null,
    "interview": null,
    "other": { "en": "", "es": "" }
  },
  "application_language": "en",
  "source_url": "https://...",
  "apply_url": "https://...",
  "summary": { "en": "...", "es": "..." },
  "notes": { "en": "", "es": "" },
  "translation_reviewed": false,
  "last_verified": "2026-10-02"
}
```

## Allowed values (enums)

- `cycle_status`: `open` | `upcoming` | `closed_reopens` | `rolling` | `unknown`
- `categories` (1+ required): `merit` | `need_based` | `first_gen` | `regional` | `demographic` | `field_specific`
- `grade_levels`: `hs_junior` | `hs_senior` | `college`
- `residency`: `el_paso_county` | `specific_districts` | `specific_schools` | `texas` | `national`
- `degree_types`: `associate` | `bachelor` | `trade_technical`
- `fields_of_study`: empty = any field. Otherwise `stem`, `cs`, `nursing`, `education`, `hospitality`, `business` (approved at Checkpoint 1. New tags still need Ian's approval, and a new tag needs a label in both i18n files or `check_i18n.py` fails)
- `demographics`: empty = no restriction. Otherwise `hispanic`, `first_gen`, `female`, `african_american`, `aapi`, `native_american`, `military_connected` (approved at Checkpoint 1; `military_connected` added there. New tags still need approval, and a new tag needs a label in both i18n files or `check_i18n.py` fails)
- `eligible_institutions`: empty = any institution
- `application_language`: `en` | `es` | `both`

## Why the schema is strict

The search and filters feature, and the AI help pre-filter, both read these structured fields. Free text is only for display. If a fact matters for matching, it goes in a structured field, not in `summary` or `notes`.

## Validation rules (`scripts/validate.py`)

**Errors (fail CI, block deploy):**

- Missing required field, wrong type, or value outside its enum
- Duplicate `id`
- Bad date format (must be ISO `YYYY-MM-DD`)
- URL not starting with `https://`
- `summary.en` empty
- `amount_min` greater than `amount_max` (when both are set)

**Warnings (print, don't fail):**

- `summary.es` empty, or `translation_reviewed: false`
- `last_verified` older than 45 days
- Deadline within 14 days (so Ian re-checks it)
- Many null requirement fields (entry may need more research)
- `cycle_status: "open"` but `deadline` is in the past. A warning, not an error, so one entry nobody got around to updating cannot block an unrelated deploy (say, an urgent bug fix during workshop week). Search and filters owns the other half of this: the UI must treat an `open` entry whose deadline has passed as closed, so an expired entry is never shown as open.
- `cycle_status: "open"` but `deadline` is null
- `cycle_status: "upcoming"` but `opens_month` is null

Output should be human-readable, listing each problem with its entry `id`.

## Evidence Rule (drafting entries from sponsor pages)
When Ian asks Claude to draft entries:
1. Sources: fetch only the entry's `source_url` and pages on the same sponsor domain linked from it (eligibility, FAQ, application pages). No aggregators, no search results, no memory.
2. Every non-null field must have a supporting quote copied verbatim from a fetched page, plus that page's URL. No quote → the field stays `null`. Reasoning from a quote ("Pell-eligible, so FAFSA is required") is NOT evidence — the conclusion must be stated on the page.
3. If a page can't be fetched (blocked, login, JavaScript-only), say so and leave that entry's fields for Ian.
4. Write the evidence to `research/batches/batch-N/evidence.md` (format below). Draft entries go in `research/batches/batch-N/drafts.json` with `last_verified: null`. They stay there until Ian approves them and gives a date. Only then do they go into `data/scholarships.json`.
5. Spanish text is drafted as usual and marked unreviewed.

## Review file format (research/batches/batch-N/evidence.md)

Older batch files stay in `research/review/`.

```markdown
## dell-scholars
Pages fetched: <url1>, <url2>
| Field | Value | Quote | Page |
|---|---|---|---|
| gpa_min | 2.4 | "…exact words…" | <url> |
Left null (no quote found): renewable, interview, …
Couldn't fetch: (none)
```
