# Tags and data fields: diagnosis

Status: DRAFT. Written December 24, 2026. Ian's answers added December 25, 2026 in section 8.
Goes in the repo at `docs/features/tags-and-data-fields/diagnosis.md`.
Based on `main` at commit `9aa5199`. Nothing in the repo has been changed.

## 1. The problem

The site's facts live in two places: structured fields, which code can filter on, and summaries, which only people can read. Most useful facts are only in the summaries. Search, filters and Recommended can't work until those facts are in the fields.

The fields have a second problem. Some can't say what the sponsor says, and an empty list can mean either "the page says anyone" or "nobody checked." Filling in tags before fixing that would mean doing it twice.

### How empty the data is (14 entries)

| Field | Empty in |
|---|---|
| `demographics` | 13 |
| `fields_of_study` | 13 |
| `eligible_institutions` | 13 |
| `citizenship_required` | 11 |
| `degree_types` | 10 |
| `grade_levels` | 3 |

## 2. What I found

### On the live site now

1. **Army ROTC's card shows the wrong citizenship rule.** The page says "Be a U.S. citizen." The requirement line on our card says "U.S. citizenship or residency required", because one label covers every "yes." The summary has it right, so the card contradicts itself. The new citizenship field fixes this.
2. **Entries that open in January will be mislabeled if nobody updates them.** Hagan, FirstLight and Hispanic Scholarship Consortium are all "upcoming" with opening month January. I ran the site's own sorting code with later dates: on February 1 it lists all three under **January 2028**. So Hagan isn't the only one that needs a manual change.
3. **FirstLight is marked `national` with no support.** Its page describes the class of 2026 award as for graduates "from El Paso, Fort Bliss, or Doña Ana." The 2027 rules aren't posted.

### In the schema

4. **`null` in a list would break the page.** `src/render.js` reads `grade_levels`, `degree_types` and `eligible_institutions` as lists. One `null` stops the script, and every card after it disappears. The data, validator and card code must change together.
5. **`/recheck` treats `null` and an empty list as the same.** Once they mean different things, `.claude/commands/recheck.md` must change too, or re-checks will miss real differences. This isn't in the overview.
6. **`college` and "freshman" can be confused.** A college freshman is `college`. The new high school levels need names that can't be misread.
7. **`first_gen` is both a category and a background tag**, and no file says when to use which.
8. **There is no way to record a certificate program.** Hispanic Scholarship Consortium accepts certificate, associate and bachelor's students. Only the last two are recorded.
9. **Question 6 in the overview misses Equitable.** Its page also says "accredited two- or four-year college or university."

### In the checks

I tested the validator with bad values. The three known gaps are real, and there are more:

| Bad value | Accepted today? | Already in the overview? |
|---|---|---|
| Bare `https://` | Yes | Yes |
| `NaN` as a number | Yes | Yes |
| `id` ending in a line break | Yes | Yes |
| `Infinity` as a number | Yes | No |
| A web address with spaces in it | Yes | No |
| `specific_districts` with no district named | Yes | No |
| Category `demographic` with no background tag | Yes | No |

`check_i18n.py` compares the language files with each other but never with the tag list. Every current tag does have a label, so nothing is broken today. The script also has no tests of its own.

## 3. Honest opinion

- **New entries matter more than perfect tags on these ones.** Nine entries are open today. If nothing is added or updated, only two are left on January 19: UTEP and El Paso Community Foundation. Hagan and Army ROTC's third round can make it four. Keep this feature small, lock the tags, and start the next batch right away.
- **A strict `null` has a cost.** Sponsors rarely write "any major" or "any background." They just don't mention it. Most entries will be `null` for those two fields, and the "Not stated" group could end up bigger than the real results. I'd still store `null`, because it's true. But in the search feature I'd treat field of study and background like GPA, where an entry with no stated limit stays in normal results. That belongs to question 16, not here.
- **The SAT field will be empty on day one.** No entry states a minimum score. Army ROTC asks for the SAT or ACT but gives no number. The field is approved and cheap, so build it. But the quiz's SAT question will do nothing until some entries have a minimum, so think again about asking it when you reach the quiz.
- **"Use only tags that an entry uses" is good for adding tags, not for removing them.** Ten of the 13 approved field-of-study and background tags are unused today. Removing them now and approving them again next batch is wasted work.

## 4. What the tags would look like

This is a preview, not approved data. It uses Ian's answers in section 8. Quotes come from the December 23 report unless marked. In the real fill, every value gets its own quote and a second blind check.

| Entry | Would change | Still needs |
|---|---|---|
| Burger King | degrees: all three | Quotes behind `merit` and `need_based` |
| Regions | residency: `texas` | Nothing |
| Taco Bell | add `need_based` | Nothing |
| Amazon | citizenship: `other_rule` | Nothing |
| APIA | citizenship: `other_rule`; background: `first_gen` | Nothing |
| UTEP | residency and grade: `null` | **Ian.** The site refuses automated reading |
| El Paso Community Foundation | grade: probably `hs_senior` | **Ian.** The portal needs a login |
| FirstLight | residency: `null` | 2027 rules, expected in January |
| Hagan | citizenship: `not_required`; degree: bachelor | Nothing |
| Equitable | degrees: associate, bachelor | A quote for `merit`, or it goes. The page refused my read today |
| Dr. Juan Andrade Jr. | citizenship: `not_required`; degrees: associate, bachelor; residency: `null`; background: `hispanic` | Evidence is the page's address only |
| JFK | grade: all four high school years | Rests on Ian's own reading. The site blocks automated reading |
| Army ROTC | citizenship: `citizens_only`; residency: `null` | Nothing |
| Hispanic Scholarship Consortium | Nothing. Certificate stays in the text for now | Nothing |

UTEP, El Paso Community Foundation and FirstLight pass the 45-day limit on December 25, and Hispanic Scholarship Consortium on January 2. All four are due for a re-check anyway, so do the re-check and the tags in one pass.

## 5. Files this touches

| File | Why |
|---|---|
| `data/scholarships.json` | New fields, then tags |
| `scripts/validate.py`, `scripts/test_validate.py` | New rules, `null` in lists, the gaps above |
| `scripts/check_i18n.py` | Fail when a tag has no label |
| `src/render.js` | Handle `null` lists and the new citizenship values. No design change |
| `src/i18n/en.json`, `src/i18n/es.json` | Labels for new values |
| `docs/schema.md`, `docs/evidence-rule.md`, `README.md` | What each value means, and the new-entry template |
| `.claude/commands/recheck.md` | `null` and an empty list are no longer equal |
| `docs/overview.md`, `docs/decisions.md` | Record the answers, close questions 1 to 8, add the four cards notes |

`src/search.js` doesn't change.

**Not in this feature:** any card design, filters, the apply button, or fixing "solicitud" in `es.json`, which is on the cards list.

## 6. How we know it's done

1. Each question from 1 to 8 in section 10 has an answer in `docs/decisions.md`.
2. The validator rejects every bad value in section 2, with a test for each.
3. Removing any tag's label from both language files makes `check_i18n.py` fail.
4. A test entry with `null` in every field that allows it still shows a working card, in both languages.
5. Every filled tag has a quote and link in the batch evidence file, or says it rests on Ian's own reading.
6. No empty list is left unless a quote supports "no restriction."
7. Army ROTC's card says U.S. citizens only.
8. Apart from intended changes, the live cards look the same before and after.

## 7. Decisions for Ian

"Q" is the question number in section 10 of the overview.

**1. What values does the citizenship field get? (Q1, Q4)**
Recommend: rename it `citizenship`, with `citizens_only`, `citizens_or_permanent_residents`, `not_required`, `other_rule` and `null` for not stated. `other_rule` means "the page has its own rule, read the text." It fits APIA, which includes three Pacific nations, and Amazon, which asks for permission to work. JFK stays `null`. Regions and Taco Bell say "legal resident," which can mean where you live or your immigration status. Leave those `null` and keep the sponsor's words in the text.

**2. Does `null` mean "not stated" and an empty list mean "the page says no restriction"? (Q3)**
Recommend: yes, as you preferred. Every empty list becomes `null` first, and goes back to empty only with a quote. `residency` allows `null` too. That moves APIA, UTEP, FirstLight, Dr. Juan Andrade Jr. and Army ROTC to `null` unless a quote turns up.

**3. What counts as proof of the application's language? (Q3)**
Recommend: opening the form and seeing it, with the date written down. Otherwise `null`. Strictly requiring a quote would remove the "application is in English" note from Spanish cards, where it helps most. You could check the six forms in one sitting, since I can't get past logins.

**4. Does "two-year or four-year" become `associate` and `bachelor`? (Q6)**
Recommend: yes, as a written rule. Two-year college is `associate`, four-year is `bachelor`, vocational or trade is `trade_technical`. This is a small exception to the Evidence Rule, so it must be written there.

**5. Which new tags do we add? (Q2)**
Recommend: only `certificate`, as a degree type. Keep every approved tag, even unused ones. Computer science entries also get `stem`, as Amazon has now.

**6. When does an entry get `merit` or `need_based`? (Q5)**
Recommend: `merit` when the page says winners are chosen on grades, achievements or judged work. A minimum GPA alone doesn't count. `need_based` when need is required or counts in choosing winners. Taco Bell then gains `need_based`, Burger King keeps it, and Equitable loses `merit` unless we find a quote. The downside is that `need_based` won't always mean need is required, so the summary must say when it's only one factor.

**7. Are background tags only for hard limits?**
Recommend: yes. A group the sponsor only focuses on goes in the category and the text. So APIA keeps the `first_gen` category without a background tag. Dr. Juan Andrade Jr. is the hard case: "Young Hispanic Leaders" is in the page's address and an image's file name, but no text I could read limits it to Hispanic students. I'd leave it untagged. The downside is that Recommended won't suggest it to a Hispanic student for that reason. You could look at the image and overrule me.

**8. How do the SAT and grade fields work?**
Recommend: `sat_min`, a whole number from 400 to 1600, for the total score only. ACT scores or section scores stay in the text. New grades are `hs_freshman` and `hs_sophomore`.

**9. How do we record "some states"? (Q7)**
Recommend: a new `residency` value, `some_states`, used only when Texas is one of them. The summary names the rule. A full state list isn't worth it for an El Paso site.

**10. How do we record a long college list? (Q8)**
Recommend: a new field, `institutions_list_url`, linking to the sponsor's list. `eligible_institutions` then names only the El Paso-area colleges we confirmed on it, such as UTEP for Hagan. Until the cards feature, the card doesn't show those names, because "For students at UTEP" would be wrong. Also, "any accredited U.S. college" counts as no restriction.

**11. Can last year's rules fill this year's tags?**
Recommend: no. FirstLight stays mostly `null` until its 2027 page is up.

**12. One release or two?**
Recommend: two. First the fields, checks and labels, with no new facts. Then the tags, with evidence. If something breaks, you'll know which half did it.

**13. Who changes the January statuses, and does the validator remind you?**
Recommend: you change Hagan on January 15 as its own small edit, not tied to this feature. Check FirstLight and Hispanic Scholarship Consortium that day too. Add a validator warning when an upcoming entry's opening month arrives. It only shows when the checks run, so put January 15 on your calendar as well.

**14. Do we fix the extra validator gaps from section 2?**
Recommend: yes, all four. They are small and in code this feature already changes.

## 8. Ian's answers, December 25, 2026

Where this differs from section 7, this section wins. The spec has the exact rules.

| # | Answer |
|---|---|
| 1 | Yes, the citizenship values as recommended |
| 2 | Yes. `null` is "not stated"; an empty list is "the page says no restriction" |
| 3 | Agents check the forms. Ian says every form so far has been in English |
| 4 | Yes |
| 5 | **Changed.** No new tags. `certificate` is parked, because few scholarships need it |
| 6 | Yes. What counts as need comes from each sponsor's own rules, never ours |
| 7 | **Changed.** Background tags are not hard limits. Tag a group when the scholarship is for it or focuses on it |
| 8 | Yes |
| 9 | **Changed.** No new value, because the site is for El Paso. Use `texas` when Texas students qualify |
| 10 | Yes, and look for more El Paso-area colleges |
| 11 | No, don't use last year's rules |
| 12 | Two merges: fields and checks, then facts |
| 13 | Yes, add the validator warning |
| 14 | Yes, fix all four |

## 9. Added December 27, 2026: opening dates

- Closing is automatic, but opening isn't. The data holds only an opening month, so Hagan won't move to "Open now" on January 15, 2027 unless someone edits it.
- If an "Opening soon" entry isn't updated, on February 1, 2027 the site lists it under January 2028.

The rules that fix this are in section 9 of `spec.md`.
