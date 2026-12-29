# Tags and data fields: spec

Status: Open items settled by Ian on December 25, 2026. Running the Part 1 prompt approves this spec.
Goes in the repo at `docs/features/tags-and-data-fields/spec.md`, next to `diagnosis.md`.

## 1. What this does

It changes the scholarship fields so they can hold what sponsors really say, then fills them in from official pages. It ships in two parts, each its own branch and merge:

- **Part 1: the containers.** New fields, new checks, new labels. No new research.
- **Part 2: the contents.** Tags filled in, each with a quote and link.

No card design, filters or apply button.

## 2. Field changes

### Citizenship
`requirements.citizenship_required` is replaced by `requirements.citizenship`:

| Value | Meaning | English label | Spanish label |
|---|---|---|---|
| `citizens_only` | Only U.S. citizens | U.S. citizens only | Solo para ciudadanos de EE. UU. |
| `citizens_or_permanent_residents` | U.S. citizens or permanent residents | U.S. citizens or permanent residents only | Solo para ciudadanos o residentes permanentes de EE. UU. |
| `not_required` | The page says citizenship isn't needed | No citizenship requirement (as today) | Sin requisito de ciudadanía (as today) |
| `other_rule` | The page has a different rule | Has its own citizenship or work rule. See the details. | Esta beca tiene una regla específica de ciudadanía o de permiso de trabajo. Revisa los detalles. |
| `null` | Not stated | Nothing shown | Nothing shown |

- `other_rule` needs the rule written in `requirements.other`.
- "Legal resident" alone isn't a citizenship rule. Leave `null` and keep the sponsor's words in the text.
- A rule for only some of the awards, like Burger King's $60,000 ones, goes in the notes.

### `null` and empty lists
For `grade_levels`, `degree_types`, `eligible_institutions`, `fields_of_study` and `demographics`:

- `null`: the page doesn't say.
- `[]`: the page says there is no restriction. It needs a quote.

`residency` and `application_language` also allow `null`. `cycle_status` keeps `unknown`. `categories` still needs at least one value.

`districts` and `schools` don't use `null`. They must name something when `residency` is `specific_districts` or `specific_schools`.

### New fields and values

| Field | Change |
|---|---|
| `sat_min` | New. Whole number from 400 to 1600, or `null`. Total score only. ACT and section scores go in the text. If set, the card shows it next to the GPA |
| `grade_levels` | Adds `hs_freshman` and `hs_sophomore`. A college freshman is still `college` |
| `institutions_list_url` | New. A link to the sponsor's own college list, or `null` |

New labels:

| Value | English | Spanish |
|---|---|---|
| `hs_freshman` | High school freshman | Estudiante de 9.º grado (freshman) de preparatoria |
| `hs_sophomore` | High school sophomore | Estudiante de 10.º grado (sophomore) de preparatoria |
| `sat_min` on the card | Minimum SAT {score} | Puntaje mínimo del SAT: {score} |

## 3. Rules for filling fields

- **Merit:** the page says winners are chosen on grades, achievements or judged work. A minimum GPA alone doesn't count.
- **Need-based:** the page says need is required or counts in choosing winners. Each sponsor decides what counts as need. Record its rule, such as an income limit, in the text, and never apply our own. If need is only one factor, the summary says so.
- **Background tags:** tag a group when the page says the scholarship is for that group or focuses on it. A tag never means "only this group." If the sponsor does require it, the summary says so in words.
- **Background categories match the tags.** The `first_gen` tag goes with the `first_gen` category. Any other background tag goes with `demographic`. The same goes for `field_specific` and `fields_of_study`.
- **Computer science** entries also get `stem`.
- **School types:** two-year college means `associate`, four-year means `bachelor`, vocational, trade or technical school means `trade_technical`. This is the one conversion the Evidence Rule allows. The quote is still recorded.
- **Residency:** where a student must live or go to school. `texas` means Texas students qualify, even if other states do too. `national` needs a quote saying it's open across the U.S. If the page sets no home rule, use `null`.
- **Colleges:** "any accredited U.S. college" counts as no restriction. When there is a long list, fill `institutions_list_url` and name only the El Paso-area colleges confirmed on it. Check for UTEP, EPCC, New Mexico State, Doña Ana Community College and Texas Tech Health Sciences Center El Paso. The card doesn't show these names until the cards feature, because "For students at UTEP" would be wrong.
- **Last year's rules** never fill this year's fields.
- **Application language:** needs a quote, or someone who opened the form and noted the date. In Part 2, agents open each form's public link without signing in or filling anything in. If they can't see a form, the value stays `en` and the evidence file says it rests on Ian's statement of December 25, 2026. Burger King stays `both`, because its page says "English, Spanish or French."

## 4. Checks

**`scripts/validate.py` gives an error for:**
- a web address with no site name, or with spaces
- `NaN` or `Infinity` as a number
- an `id` ending in a line break
- `specific_districts` or `specific_schools` with nothing named
- a background or field category that doesn't match its tags, in either direction
- `sat_min` outside 400 to 1600, or not a whole number
- `other_rule` with no English text in `requirements.other`
- `institutions_list_url` that isn't a valid `https://` address

**It gives a warning for:** an `upcoming` entry whose opening month is this month or one of the last two. Example: "opens_month was January. Check whether it has opened, and update cycle_status." It only shows when the checks run, so it doesn't replace a calendar reminder.

**`scripts/check_i18n.py` fails** when any allowed value has no label in either file. It reads the values from `validate.py`, so there is one list. It covers categories, residency, grades, degrees, fields, backgrounds, cycle status and citizenship.

Every new rule gets a test in `scripts/test_validate.py`, including the label check. The GitHub workflows don't change.

## 5. Part 1: containers

Existing data is converted like this, and nothing else changes:

| Now | Becomes |
|---|---|
| Hagan and Dr. Juan Andrade Jr.: citizenship `false` | `not_required` |
| Army ROTC: citizenship `true` | `citizens_only`, from the quote "Be a U.S. citizen" |
| Every other citizenship value | `null`, as now |
| Empty `grade_levels`, `degree_types`, `eligible_institutions`, `fields_of_study`, `demographics` | `null` |
| APIA: no background tag | `first_gen`, to match its category. The quote is in the December 23 report |
| `sat_min`, `institutions_list_url` | `null` on all 14 |
| `residency`, `application_language` | Unchanged until Part 2 |

`src/render.js` must treat `null` like an empty list, so one entry can't break the page.

Also updated: `docs/schema.md`, `docs/evidence-rule.md`, `README.md` (field notes and template), `.claude/commands/recheck.md` (`null` and `[]` now differ), `docs/decisions.md`, and `docs/overview.md`: close questions 1 to 8 and add the four cards notes to section 3.

**What students will see:** Army ROTC's citizenship line is corrected. Nothing else changes.

## 6. Part 2: contents

Done on December 27, 2026. This is how it was really checked. By Ian's decision, it reused the December 23 quotes instead of sending two agents to every entry.

1. **Nine entries checked on December 23:** Burger King, Regions, Taco Bell, Amazon, APIA, Hagan, Equitable, Dr. Juan Andrade Jr. and Army ROTC. Claude looked for the December 23 quotes again on the live pages. APIA, Hagan and Army ROTC also got one new blind agent each. Regions blocked the check, so its quotes come from the December 23 report.
2. **Three entries fully re-checked:** UTEP, FirstLight and Hispanic Scholarship Consortium. Two agents checked each one. The second never saw the first one's results or our current values. Ian approved the UTEP pages to use, and read the application form for the Loya deadline.
3. **Two entries only Ian could read:** El Paso Community Foundation, behind a login, and JFK, which blocks agents.
4. Evidence is in [evidence.md](../../../research/batches/tags-2026-12-26/evidence.md): field, value, exact quote, link. A script matched every linked quote word for word with a saved copy of its page, or with the December 23 report for Regions.
5. Ian got one table of proposed tags and disagreements, plus three random entries to check by hand. Ian confirmed JFK and Regions, and did not check Army ROTC.
6. Only approved values went into `data/scholarships.json`. Ian gave the new `last_verified` dates.
7. Two fresh agents checked the Spanish of the four entries whose text changed.

The expected result for each entry is in section 4 of `diagnosis.md`. It is a preview, not evidence.

Dr. Juan Andrade Jr. gets `hispanic` and the `demographic` category by Ian's decision. The evidence file must say the support is the page's address, ".../scholarship-for-young-hispanic-leaders/", and that the page's text states no heritage rule.

## 7. Done when

**Part 1**
- Every bad value in section 4 is rejected, with a test.
- Removing a tag's label from both language files makes the check fail.
- A temporary entry with `null` in every field that allows it shows a working card in both languages. It is never saved.
- Before and after, the cards differ only on Army ROTC's citizenship line.
- All existing checks and the build pass, and a fresh agent finds no mismatch with this spec.
- Two fresh agents have checked the new Spanish labels.
- Ian has looked at the preview on a phone in both languages.

**Part 2**
- Every filled value has a quote and link, or says it rests on Ian's reading or decision.
- No empty list is left without a quote for "no restriction."
- The report counts entries per category and per residency.

## 8. Settled by Ian, December 25, 2026

1. Background tags cover groups a scholarship focuses on, not only ones it requires.
2. Regions is recorded as `texas`. No "some states" value.
3. Agents check the language of each application form. Ian says every form so far has been in English.
4. Two parts: containers first, then contents.
5. Parked: a `certificate` degree type. Too few scholarships need it now. Until then, a certificate program is mentioned only in the text.

## 9. Added December 27, 2026: opening dates

The problem is in section 9 of `diagnosis.md`.

### The field
`opens_on` is a `YYYY-MM-DD` date or `null`, right after `opens_month`, and required on every entry. It holds the exact opening day, only when the official page gives one.

Hagan gets `2027-01-15`, from the quote "Application available January 15, 2027." in the [December 23 report](../../../research/batches/recheck-2026-12-23/report.md). Every other entry gets `null`.

### How the site behaves
The logic is in `src/search.js`, with no page code.

**An upcoming entry with `opens_on`:**
- From that day, by the student's own calendar, it counts as open until its deadline passes. It shows in "Open now" and not in "Opening soon."
- Before that day, it stays in "Opening soon" under the month and year of `opens_on`, and its card shows the exact date.

**An upcoming entry with only `opens_month`:**
- It never opens by itself.
- Its expected month is the first one with that number on or after the month of its `last_verified` date. Verified December 27, 2026 with month 1 means January 2027.
- Through the end of that month, it stays under the month heading.
- After that month ends, it is hidden: not shown anywhere on the site.

**An upcoming entry with neither** is hidden too.

**A hidden entry** stays in `data/scholarships.json`. It comes back by itself once its data has a new date, a new month or an open status. If a re-check finds the month has passed and the page gives no new date, `opens_month` is cleared and the entry stays hidden.

Hiding these entries is Ian's decision of December 27, 2026. It replaces an earlier plan, never released, to list them as not confirmed. It also removes the "Dates not posted yet" group.

### Text

| Where | English | Spanish |
|---|---|---|
| Card, before the opening day | Opens: January 15, 2027 | Abre: 15 de enero de 2027 |
| "Open now," when both sections are empty | Nothing is open right now. Check back soon. | No hay becas abiertas en este momento. Vuelve pronto para ver si hay becas nuevas. |

When "Open now" is empty but "Opening soon" isn't, the page keeps its current message, which points to "Opening soon."

The text is in `src/i18n/`, and the code fills in the date. The card uses its current styles, and the opening date shares the deadline's band.

### Checks
- **Error:** `opens_on` is missing, isn't a real date, doesn't match `opens_month`, or is after the deadline.
- **Warning:** an entry is hidden, for as long as it's hidden.
- The "may have opened" warning in section 4 is only for entries without `opens_on`, and the hidden warning replaces it once the entry is hidden.
