# Schema (locked after Checkpoint 1, changed December 25 and 27, 2026)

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
| `opens_on` | date | Can be `null` | `YYYY-MM-DD`, in `opens_month` and not after `deadline` | Exact day applications open, only when the official page gives one |
| `categories` | list | 1+ required | `merit`, `need_based`, `first_gen`, `regional`, `demographic`, `field_specific` | Kinds of scholarship |
| `grade_levels` | list | Can be `null` or empty | `hs_freshman`, `hs_sophomore`, `hs_junior`, `hs_senior`, `college` | Who can apply, by grade. A college freshman is `college` |
| `residency` | text | Can be `null` | `el_paso_county`, `specific_districts`, `specific_schools`, `texas`, `national` | Where a student must live or go to school. `texas` means Texas students qualify, even if other states do too. `national` needs a quote saying it is open across the U.S. |
| `districts` | list | List can be empty, never `null` | Any names. At least one when `residency` is `specific_districts` | School districts, when limited to some |
| `schools` | list | List can be empty, never `null` | Any names. At least one when `residency` is `specific_schools` | High schools, when limited to some |
| `eligible_institutions` | list | Can be `null` or empty | Any names | Colleges where the award can be used. "Any accredited U.S. college" counts as no restriction. When the sponsor has a long list, name only the El Paso-area colleges confirmed on it |
| `institutions_list_url` | web address | Can be `null` | Starts with `https://` | The sponsor's own list of colleges. When set, the card doesn't show the names in `eligible_institutions` |
| `degree_types` | list | Can be `null` or empty | `associate`, `bachelor`, `trade_technical` | Degrees the award covers |
| `gpa_min` | number | Can be `null` | 0 to 5 | Lowest GPA accepted |
| `sat_min` | whole number | Can be `null` | 400 to 1600 | Lowest total SAT score accepted. ACT and section scores go in the text |
| `fields_of_study` | list | Can be `null` or empty | `stem`, `cs`, `nursing`, `education`, `hospitality`, `business` | Fields the award is for. `cs` entries also get `stem` |
| `demographics` | list | Can be `null` or empty | `hispanic`, `first_gen`, `female`, `african_american`, `aapi`, `native_american`, `military_connected` | Groups the award is for or focuses on. A tag never means "only this group" |
| `requirements` | object | Yes | The seven fields below | What an application needs |
| `requirements.essay_required` | true/false | Can be `null` | `true`, `false` | Needs an essay |
| `requirements.recs_needed` | whole number | Can be `null` | 0 or more | How many recommendation letters |
| `requirements.fafsa_required` | true/false | Can be `null` | `true`, `false` | Needs the FAFSA |
| `requirements.accepts_tasfa` | true/false | Can be `null` | `true`, `false` | Accepts the TASFA |
| `requirements.citizenship` | text | Can be `null` | `citizens_only`, `citizens_or_permanent_residents`, `not_required`, `other_rule` | The citizenship rule. See "Citizenship" below |
| `requirements.interview` | true/false | Can be `null` | `true`, `false` | Needs an interview |
| `requirements.other` | `{ en, es }` text | Text can be empty, except English when `citizenship` is `other_rule` | Any | Any other requirement |
| `application_language` | text | Can be `null` | `en`, `es`, `both` | Language of the application form |
| `source_url` | web address | Yes | Starts with `https://` | Official page the facts came from |
| `apply_url` | web address | Can be `null` | Starts with `https://` | The application form |
| `summary` | `{ en, es }` text | English required; Spanish can be empty | Any | Short description on the card |
| `notes` | `{ en, es }` text | Text can be empty | Any | Extra details |
| `translation_reviewed` | true/false | Yes | `true`, `false` | Whether the entry's Spanish is approved |
| `last_verified` | date | Yes | `YYYY-MM-DD` | Day the entry was last verified |

## What null means

**Unknown = `null`, wherever the table says a field can be `null`. Never guess.** The validator rejects `null` in every other field. In those:

- `{ en, es }` text uses empty text, `""`. `summary.en` can't be empty.
- `cycle_status` uses `unknown`.
- `categories` always needs at least one value.
- `districts` and `schools` use an empty list, `[]`.

## `null` and an empty list are different

For `grade_levels`, `degree_types`, `eligible_institutions`, `fields_of_study` and `demographics`:

| Value | Meaning | Evidence |
|---|---|---|
| `null` | The page doesn't say | None needed |
| `[]` | The page says there is no restriction | Needs a quote |

Cards show nothing for either one. Search and filters will need the difference.

## When an `upcoming` entry opens

| It has | What the site does |
|---|---|
| `opens_on` | Opens it by itself on that day, until its deadline passes |
| Only `opens_month` | Never opens it by itself. A person confirms it opened and updates `cycle_status`. Hidden once its expected month ends |
| Neither | Hides it |

With only `opens_month`, the expected month is the first one with that number on or after the month of `last_verified`.

A hidden entry stays in the data. It comes back once it gets a new date, a new month or an open status.

## Citizenship

| Value | Meaning |
|---|---|
| `citizens_only` | Only U.S. citizens |
| `citizens_or_permanent_residents` | U.S. citizens or permanent residents |
| `not_required` | The page says citizenship isn't needed |
| `other_rule` | The page has a different rule. Write it in `requirements.other` |
| `null` | The page doesn't say |

- "Legal resident" alone isn't a citizenship rule. Leave `null` and keep the sponsor's words in the text.
- A rule for only some of the awards, like Burger King's $60,000 ones, goes in `notes`.

This field replaced `citizenship_required`, which was only true or false and couldn't say "citizens only."

## When to use each category

- **`merit`:** the page says winners are chosen on grades, achievements or judged work. A minimum GPA alone doesn't count.
- **`need_based`:** the page says need is required or counts in choosing winners. What counts as need is the sponsor's own rule, recorded in the text. If need is only one factor, the summary says so.
- **`first_gen`:** goes with the `first_gen` tag in `demographics`.
- **`demographic`:** goes with any other tag in `demographics`.
- **`field_specific`:** goes with any tag in `fields_of_study`.

The last three must match in both directions, or the validator fails.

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
  "opens_on": null,
  "categories": ["need_based", "regional"],
  "grade_levels": ["hs_senior"],
  "residency": "el_paso_county",
  "districts": [],
  "schools": [],
  "eligible_institutions": ["UTEP", "EPCC"],
  "institutions_list_url": null,
  "degree_types": ["associate", "bachelor"],
  "gpa_min": 2.7,
  "sat_min": null,
  "fields_of_study": null,
  "demographics": null,
  "requirements": {
    "essay_required": null,
    "recs_needed": null,
    "fafsa_required": null,
    "accepts_tasfa": null,
    "citizenship": null,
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

`check_i18n.py` fails if any allowed value has no label in either file. It reads the values from `validate.py`. `application_language` is left out because its values are never shown.

## Why the schema is strict

The search and filters feature, and the AI help pre-filter, both read these structured fields. Free text is only for display. If a fact matters for matching, it goes in a structured field, not in `summary` or `notes`.

## Validation rules (`scripts/validate.py`)

**Errors (fail CI, block deploy):**

- The file is missing, isn't valid JSON, or isn't a list of entries
- Missing required field, wrong type, or value outside its enum
- `null` in a field that can't be `null`
- An unexpected field, or a language other than `en` and `es` in a text block
- Duplicate `id`
- Badly formed `id` (only lowercase letters, numbers and single hyphens, with no line break at the end)
- `name` or `sponsor` empty
- `categories` empty
- The same value twice in `categories`, `grade_levels`, `degree_types`, `fields_of_study` or `demographics`
- An empty name in `districts`, `schools` or `eligible_institutions`
- A number out of range: `gpa_min` outside 0 to 5, `sat_min` outside 400 to 1600, `opens_month` outside 1 to 12, or a negative amount or `recs_needed`
- Bad date format (must be ISO `YYYY-MM-DD`), or a date that doesn't exist
- `opens_on` in a different month from `opens_month`, or after `deadline`
- `NaN` or `Infinity` as a number
- URL not starting with `https://`, with no real site name (like `example.org`), or with spaces
- `specific_districts` with no district named, or `specific_schools` with no school named
- A `first_gen`, `demographic` or `field_specific` category with no matching tag, or a tag without its category
- `citizenship` is `other_rule` but `requirements.other` has no English text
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
- An `upcoming` entry the site hides, because its expected month ended or it has no `opens_on` or `opens_month`. This shows for as long as the entry is hidden
- `cycle_status: "upcoming"`, `opens_on` is null, and `opens_month` is this month or one of the last two, so it may have opened. Not shown while the entry is hidden, because the warning above covers it. This only shows when the checks run, so it doesn't replace a calendar reminder
- An `id` starting with `example-` (a leftover placeholder entry)

Output should be human-readable, listing each problem with its entry `id`.
