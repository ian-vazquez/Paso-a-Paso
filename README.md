# Paso a Paso — El Paso Scholarship Finder

A free, bilingual (English/Spanish) scholarship search site for El Paso-area high
school students and their families. It is live at https://pasoapaso.app.

**No accounts. No cookies. No analytics. No third-party scripts.** The only thing
the site stores is the visitor's language choice, in their own browser. That claim
is on the page, so it has to stay literally true — see `CLAUDE.md` for the rules
that protect it.

`CLAUDE.md` says how work gets done, and `docs/overview.md` says what we're
building. If this README ever contradicts either one, they win.

---

## Requirements

| Tool | Version | Why |
| :--- | :--- | :--- |
| Node.js | 24 or newer | Vite dev server and build; enforced by `engines` in package.json |
| Python | 3.10 or newer | `scripts/validate.py` (standard library only) |
| Firebase CLI | any recent | only needed for manual deploys; CI deploys on its own |

---

## Getting started

```bash
npm ci             # first time only
npm run dev        # http://localhost:5173
```

Other commands:

```bash
npm run build      # production build into dist/
npm run preview    # serve the built site locally
npm run validate   # check data/scholarships.json
npm test           # search tests in tests/

python3 scripts/test_validate.py   # tests for the validator itself
python3 scripts/check_i18n.py      # en.json and es.json must stay in step
```

---

## Project layout

```
index.html                 the page shell; text comes from the i18n files
src/main.js                entry point: language toggle and page setup
src/search.js              filtering + sorting. PURE FUNCTIONS ONLY, no DOM
src/render.js              all DOM building
src/i18n.js                the translation helper (no library)
src/i18n/en.json           English UI strings
src/i18n/es.json           Spanish UI strings
src/styles.css             base styles; system fonts, no web font request
src/design-c.css           the live design, loaded after styles.css
public/                    icons, copied into the build as they are
data/scholarships.json     the scholarship list — the heart of the project
scripts/validate.py        schema + sanity checks; CI runs this
scripts/test_validate.py   tests for the validator and the label check
scripts/check_i18n.py      en/es key parity, and a label for every tag; CI runs this too
tests/search.test.js       tests for search.js; CI runs this too
docs/overview.md           what we're building, and in what order
docs/schema.md             every field, allowed values and validation rules
docs/evidence-rule.md      how facts are sourced, and the review file format
docs/frontend-rules.md     cards, language and accessibility rules
docs/decisions.md          decisions already made
research/                  evidence and candidates, kept as records
design-archive/            old designs, not built or deployed
.claude/commands/          repeatable prompts, such as /recheck
.github/workflows/         checks, PR previews and the live deploy
```

Files that apply to the whole site sit directly in `docs/`. Each feature gets its
own folder, `docs/features/<feature>/`, holding its `diagnosis.md` and `spec.md`
together. Example: `docs/features/cards-and-tabs/`. A folder is made when that
feature starts.

Two rules about this layout are worth repeating:

- **`search.js` must never touch the DOM.** A later AI help feature will
  reuse the same filtering logic. DOM code in there would break that.
- **No user-facing string belongs in a `.js`, `.html` or `.css` file.** Every one
  comes from `src/i18n/en.json` and `src/i18n/es.json`.

---

## How to add a scholarship

This is the part that matters most. The site's promise is that every entry is
real, sourced, and dated. **Only add facts you read on the sponsor's own page.**

### 1. Verify it first

Open the sponsor's official page. Not a scholarship aggregator, not a blog, not
an AI answer. If a fact is not on that page,
or on a page it links to on the sponsor's own site, it is unknown.

### 2. Copy the template

Add an object to the array in `data/scholarships.json`:

```json
{
  "id": "sponsor-name-2026",
  "name": "Scholarship name as the sponsor writes it",
  "sponsor": "Who gives the money",
  "amount_min": null,
  "amount_max": null,
  "amount_display": { "en": "", "es": "" },
  "renewable": null,
  "deadline": null,
  "cycle_status": "unknown",
  "opens_month": null,
  "opens_on": null,
  "categories": [],
  "grade_levels": null,
  "residency": null,
  "districts": [],
  "schools": [],
  "eligible_institutions": null,
  "institutions_list_url": null,
  "degree_types": null,
  "gpa_min": null,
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
  "application_language": null,
  "source_url": "https://",
  "apply_url": null,
  "summary": { "en": "", "es": "" },
  "notes": { "en": "", "es": "" },
  "translation_reviewed": false,
  "last_verified": "YYYY-MM-DD"
}
```

`categories` can't stay empty, so add at least one. `districts` and `schools` never
use `null` either. Leave them as `[]` when they don't apply.

### 3. The one rule that matters most

> **Unknown is `null`. Never a guess.**

A fact we don't have is hidden on the card. A guessed deadline can cost a
student a scholarship. If the page is vague, leave the structured field `null`
and explain what it actually says in `notes`.

In a list, `null` and `[]` mean different things. `null` means the page doesn't
say. `[]` means the page says there is no restriction, and it needs a quote.

Not every field accepts `null`. `docs/schema.md` lists which ones do, and what the
others use instead.

### 4. Field notes

| Field | What goes in it |
| :--- | :--- |
| `id` | lowercase, hyphens, no spaces; must be unique and stable — it may end up in a shared URL |
| `amount_min` / `amount_max` | numbers, for sorting. Set both to `null` if the award varies |
| `amount_display` | what a student reads, e.g. "Varies; up to $2,000". Free text |
| `cycle_status` | `open`, `upcoming`, `closed_reopens`, `rolling`, `unknown` |
| `opens_month` | month number 1–12 for when applications open; `null` if not stated. An `upcoming` entry with neither this nor `opens_on` is hidden from the site |
| `opens_on` | exact opening day, `YYYY-MM-DD`, only if the page gives one. It must be in `opens_month`. An `upcoming` entry opens by itself that day |
| `categories` | at least one: `merit`, `need_based`, `first_gen`, `regional`, `demographic`, `field_specific` |
| `grade_levels` | `hs_freshman`, `hs_sophomore`, `hs_junior`, `hs_senior`, `college`. A college freshman is `college` |
| `residency` | one of `el_paso_county`, `specific_districts`, `specific_schools`, `texas`, `national`. `null` if the page sets no home rule. Use `texas` when Texas students qualify, even if other states do too |
| `districts` / `schools` | required when `residency` is `specific_districts` or `specific_schools`. Otherwise `[]` |
| `eligible_institutions` | colleges where the award can be used. `[]` only if the page says any college. For a long list, name only the El Paso-area ones confirmed on it |
| `institutions_list_url` | link to the sponsor's own college list. `null` if there is none |
| `degree_types` | `associate`, `bachelor`, `trade_technical` |
| `gpa_min` | the number the sponsor states, e.g. `2.5`. `null` if not stated |
| `sat_min` | lowest total SAT score, 400 to 1600. ACT and section scores go in the text |
| `fields_of_study` | `[]` only if the page says any field. Otherwise: `stem`, `cs`, `nursing`, `education`, `hospitality`, `business` |
| `demographics` | groups the scholarship is for or focuses on, even if it doesn't require them. `[]` only if the page says there is no restriction. Otherwise: `hispanic`, `first_gen`, `female`, `african_american`, `aapi`, `native_american`, `military_connected` |
| `requirements.recs_needed` | how many letters, as a number |
| `requirements.citizenship` | `citizens_only`, `citizens_or_permanent_residents`, `not_required`, `other_rule`. `other_rule` needs the rule written in `requirements.other` |
| `application_language` | `en`, `es`, or `both` — the language of the **application form**, not the summary. `null` if nobody has seen the form and the page doesn't say |
| `source_url` | the page you verified against. Shown on every card. Required, `https://` |
| `apply_url` | the form itself, if it is a different page. `null` otherwise |
| `summary.en` | 1–3 plain sentences. Required. Write for a 17-year-old, not a grant officer |
| `translation_reviewed` | `false` unless Ian has personally approved this entry's Spanish |
| `last_verified` | the date the entry was checked against the source page. Only Ian decides an entry is verified |

Adding a tag that is not in the `fields_of_study` or `demographics` lists needs
approval first, because the filters and a later AI help feature both read them.
The lists live in `scripts/validate.py`, so a new tag shows up in a diff. A new
tag also needs a label in **both** `en.json` and `es.json`, because an unlabelled
tag would render as a raw `snake_case` string on a card. `check_i18n.py` fails the
build if a label is missing from either file, and names the missing one.

Categories must match tags. The `first_gen` tag goes with the `first_gen` category,
any other `demographics` tag goes with `demographic`, and any `fields_of_study` tag
goes with `field_specific`. The validator fails if one is there without the other.

### 5. Validate before committing

```bash
npm run validate
```

Errors must be fixed — CI will refuse to deploy. Warnings are prompts for a
human, not blockers:

| Warning | What to do |
| :--- | :--- |
| `summary.es` is empty | Spanish visitors see the English summary with a note. Fine for now |
| `translation_reviewed is false` | normal. The card shows the "Traducción en revisión" note unless Ian approves the entry |
| `last_verified` older than 45 days | re-open the source page and re-date it |
| deadline within 14 days | confirm it is still accurate before the next deploy |
| 4+ requirement fields null | the entry could use more research, if the source supports it |
| `opens_month was January…` | an `upcoming` entry with no `opens_on` may have opened. Check the page and update `cycle_status` |
| `hidden from the site…` | an `upcoming` entry isn't shown, because its expected month ended unconfirmed or it has no opening date. Check the page and update its dates or `cycle_status` |
| `open` but the deadline has passed | change `cycle_status`; the site treats it as closed regardless |
| placeholder example entry | the two `example-` entries must be deleted before launch |

Useful flag when checking date-sensitive rules:

```bash
python3 scripts/validate.py --today 2026-10-15   # pretend it is October 15
```

### 6. Spanish translations

Claude drafts Spanish text and always leaves `translation_reviewed: false`. Two
fresh agents check it, as the Spanish section of `CLAUDE.md` describes, and Ian
sees only the problems. The flag changes only if Ian approves that entry
personally. Until then the Spanish page still shows the draft, with a
"Traducción en revisión — ¿ves un error? Avísanos" note linking to the feedback form. Only an entry with no Spanish summary at all is
shown in English, with a note saying so.

`src/i18n/es.json` carries a `_meta` block that says how the UI strings were
reviewed. Keys starting with `_` are ignored by `src/i18n.js`.

---

## Re-verification

The site's trust rests on `last_verified`. Once a month:

```bash
npm run validate
```

Then type `/recheck` in Claude Code. It compares every entry that is due with its
official page, writes a report in `research/batches/`, and waits. Nothing in the
data changes until Ian approves the report and gives a date. To check particular
entries, add their ids: `/recheck id-one id-two`.

To do it by hand instead (Ian only), work the "older than 45 days" warnings: open each source
page, correct anything that changed, and re-date the entry. If an `upcoming` entry has only `opens_month`, its expected month has
passed, and the page gives no new date, also clear `opens_month`, and the entry stays hidden. If a link is dead, fix or remove the entry —
never leave a card pointing at a 404.

---

## Deploying

Deploys are automatic. Nobody should need to run `firebase deploy` by hand.

| Event | What happens |
| :--- | :--- |
| push to any branch | `validate.yml` checks the data, runs the validator's tests, checks en/es parity, and runs the search tests |
| open a pull request | data is validated, the site is built, and a temporary preview URL is posted to the PR |
| merge to `main` | data is validated, the search tests run, the site is built, and it deploys to production |

Validation runs *before* the build in both Firebase workflows, so malformed data
can never reach production. These three checks run in all three workflows:

```bash
python3 scripts/validate.py        # the data
python3 scripts/test_validate.py   # the validator's own tests
python3 scripts/check_i18n.py      # English and Spanish in step
```

`npm test` also runs on every push and before every production deploy, so a
broken search cannot go live.

`check_i18n.py` is there because "bilingual from the start" fails quietly: a key
added to `en.json` and forgotten in `es.json` does not crash anything — it just
puts an English word in the middle of a Spanish page, where nobody notices until
a student does.

**Merging to `main` is a production deploy, so only Ian merges.** Ian also creates
the branches, commits and pushes. Claude only suggests commit messages. The one
exception is the January and February 2027 opening check, described in the Git
section of `CLAUDE.md`.

Firebase project: `scholarship-site-fd70f`. The deploy credential lives in the
GitHub Actions secret `FIREBASE_SERVICE_ACCOUNT_SCHOLARSHIP_SITE_FD70F`. It is
never in this repo, and it never gets pasted into a chat.

The project has two Hosting sites. Deploys go to the `pasoapaso` site,
live at https://pasoapaso.app, through the deploy target `live`, which `.firebaserc`
maps to that site and `firebase.json` and both workflows name. The project's
original site (https://scholarship-site-fd70f.web.app) no longer receives deploys
and shows whatever was last published there. https://pasoapaso.web.app is the Firebase
address for the live site and still works.

`firebase.json` also sets a few response headers: long-lived caching for hashed
assets in `/assets/**`, no caching for `index.html` so a deploy is picked up
immediately, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: no-referrer`
so that clicking through to a scholarship does not tell the sponsor where the
student came from.

---

## Accessibility and mobile

Most visitors arrive by QR code on a phone, so the baseline is:

- works at 360px wide, with tap targets at least 44px tall
- semantic HTML, a label on every input, visible focus rings, full keyboard use
- WCAG AA contrast in both the light and dark palettes
- no layout that breaks when Spanish runs 20–30% longer than English

Check the Spanish layout before merging anything. It is the easy thing to forget.
