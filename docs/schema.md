# Schema (locked after Checkpoint 1)

Every entry in `data/scholarships.json` follows this shape. Every field must be present, even when its value is `null` or empty. "Yes" under Required means it must also have a value.

| Field | Type | Required | Allowed values | Meaning |
|---|---|---|---|---|
| `id` | text | Yes | Lowercase letters, numbers and single hyphens. Unique | The entry's permanent name in the data |
| `name` | text | Yes | Any | Scholarship name |
| `sponsor` | text | Yes | Any | Who gives the money |
| `amount_min` | number | Can be `null` | 0 or more | Lowest award, in dollars |
| `amount_max` | number | Can be `null` | 0 or more, and not below `amount_min` | Highest award, in dollars |
| `amount_display` | `{ en, es }` text | Text can be empty | Any | The award as a student reads it |
| `renewable` | true/false | Can be `null` | `true`, `false` | Whether the award can be renewed |
| `deadline` | date | Can be `null` | `YYYY-MM-DD` | Last day to apply |
| `cycle_status` | text | Yes | `open`, `upcoming`, `closed_reopens`, `rolling`, `unknown` | Where the scholarship is in its cycle |
| `opens_month` | whole number | Can be `null` | 1 to 12 | Month applications open |
| `categories` | list | 1+ required | `merit`, `need_based`, `first_gen`, `regional`, `demographic`, `field_specific` | Kinds of scholarship |
| `grade_levels` | list | List can be empty | `hs_junior`, `hs_senior`, `college` | Who can apply, by grade |
| `residency` | text | Yes | `el_paso_county`, `specific_districts`, `specific_schools`, `texas`, `national` | Where a student must live or study |
| `districts` | list | List can be empty | Any names | School districts, when limited to some |
| `schools` | list | List can be empty | Any names | High schools, when limited to some |
| `eligible_institutions` | list | List can be empty | Any names; empty = any institution | Colleges where the award can be used |
| `degree_types` | list | List can be empty | `associate`, `bachelor`, `trade_technical` | Degrees the award covers |
| `gpa_min` | number | Can be `null` | 0 to 5 | Lowest GPA accepted |
| `fields_of_study` | list | List can be empty | `stem`, `cs`, `nursing`, `education`, `hospitality`, `business`; empty = any field | Fields the award is for |
| `demographics` | list | List can be empty | `hispanic`, `first_gen`, `female`, `african_american`, `aapi`, `native_american`, `military_connected`; empty = no restriction | Groups the award is limited to |
| `requirements` | object | Yes | The seven fields below | What an application needs |
| `requirements.essay_required` | true/false | Can be `null` | `true`, `false` | Needs an essay |
| `requirements.recs_needed` | whole number | Can be `null` | 0 or more | How many recommendation letters |
| `requirements.fafsa_required` | true/false | Can be `null` | `true`, `false` | Needs the FAFSA |
| `requirements.accepts_tasfa` | true/false | Can be `null` | `true`, `false` | Accepts the TASFA |
| `requirements.citizenship_required` | true/false | Can be `null` | `true`, `false` | Has a citizenship requirement |
| `requirements.interview` | true/false | Can be `null` | `true`, `false` | Needs an interview |
| `requirements.other` | `{ en, es }` text | Text can be empty | Any | Any other requirement |
| `application_language` | text | Yes | `en`, `es`, `both` | Language of the application form |
| `source_url` | web address | Yes | Starts with `https://` | Official page the facts came from |
| `apply_url` | web address | Can be `null` | Starts with `https://` | The application form |
| `summary` | `{ en, es }` text | English required; Spanish can be empty | Any | Short description on the card |
| `notes` | `{ en, es }` text | Text can be empty | Any | Extra details |
| `translation_reviewed` | true/false | Yes | `true`, `false` | Whether the entry's Spanish is approved |
| `last_verified` | date | Yes | `YYYY-MM-DD` | Day the entry was last verified |

## What null means

**Unknown = `null`, wherever the table says a field can be `null`. Never guess.** The validator rejects `null` in every other field. In those, today:

- Lists use an empty list, `[]`.
- `{ en, es }` text uses empty text, `""`. `summary.en` can't be empty.
- `cycle_status` uses `unknown`.
- `residency` and `application_language` have no way to say "unknown."

The tags task may change this. See the open list in section 10 of [overview.md](overview.md).

## Example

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

## Tags

- `fields_of_study` (approved at Checkpoint 1. New tags still need Ian's approval, and a new tag needs a label in both i18n files)
- `demographics` (approved at Checkpoint 1; `military_connected` added there. New tags still need approval, and a new tag needs a label in both i18n files)

`check_i18n.py` fails if a label is in only one of the two files. It doesn't catch a tag with no label in either one, so check that by hand.

## Why the schema is strict

The search and filters feature, and the AI help pre-filter, both read these structured fields. Free text is only for display. If a fact matters for matching, it goes in a structured field, not in `summary` or `notes`.

## Validation rules (`scripts/validate.py`)

**Errors (fail CI, block deploy):**

- The file is missing, isn't valid JSON, or isn't a list of entries
- Missing required field, wrong type, or value outside its enum
- `null` in a field that can't be `null`
- An unexpected field, or a language other than `en` and `es` in a text block
- Duplicate `id`
- Badly formed `id` (only lowercase letters, numbers and single hyphens)
- `name` or `sponsor` empty
- `categories` empty
- The same value twice in `categories`, `grade_levels`, `degree_types`, `fields_of_study` or `demographics`
- An empty name in `districts`, `schools` or `eligible_institutions`
- A number out of range: `gpa_min` outside 0 to 5, `opens_month` outside 1 to 12, or a negative amount or `recs_needed`
- Bad date format (must be ISO `YYYY-MM-DD`), or a date that doesn't exist
- URL not starting with `https://`
- `summary.en` empty
- `amount_min` greater than `amount_max` (when both are set)

**Warnings (print, don't fail):**

- `summary.es` empty, or `translation_reviewed: false`
- `last_verified` older than 45 days, or in the future
- Deadline within 14 days (so Ian re-checks it)
- Many null requirement fields (entry may need more research): 4 or more of the 6, not counting `other`
- `cycle_status: "open"` but `deadline` is in the past. A warning, not an error, so one entry nobody got around to updating cannot block an unrelated deploy (say, an urgent bug fix during workshop week). Search and filters owns the other half of this: the UI must treat an `open` entry whose deadline has passed as closed, so an expired entry is never shown as open.
- `cycle_status: "upcoming"` but `deadline` is in the past
- `cycle_status: "open"` but `deadline` is null
- `cycle_status: "upcoming"` but `opens_month` is null
- An `id` starting with `example-` (a leftover placeholder entry)

Output should be human-readable, listing each problem with its entry `id`.
