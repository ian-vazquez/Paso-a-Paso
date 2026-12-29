# Paso a Paso: Overview Spec

Status: APPROVED by Ian, December 23, 2026.
Location in the repo: `docs/overview.md`

This file holds only what is true across the whole site. Each feature gets its own folder, `docs/features/<feature>/`, with its diagnosis note and spec together. If a feature spec disagrees with this file, stop and ask Ian.

## 1. Goal

Help El Paso-area students find scholarships and programs they can really apply to, in English or Spanish, with facts checked against the official source.

It should be useful to every high school grade, not only seniors.

Goal: 40 to 60 verified entries. This is never a quota, and a weak entry is never added to reach it.

## 2. Tabs

| Tab | What it holds | When it appears |
|---|---|---|
| Scholarships | Every current scholarship | Now |
| Programs | Things students apply to: summer college programs, internships, competitions, dual enrollment | Once about 10 verified entries exist |
| Recommended | Entries from the other tabs that fit the student's quiz answers | Only after a student has taken the quiz |
| My List | Entries the student saved | When saving ships |
| Dates | Scholarship deadlines, opening dates and Paso a Paso workshops | When the Dates feature ships |

- No empty or "coming soon" tabs.
- Career information (salaries, job descriptions) is out of scope for now.

### Dates
- A list grouped by month, not a calendar grid.
- If a sponsor gives only a month, show the month. Never guess a day.
- Each workshop shows its date, time, place, who can come, a one or two sentence summary of what it's for, and a sign-up link if there is one. All of it is in English and Spanish.
- Workshops get their own data file, `data/workshops.json`, not `data/scholarships.json`.
- Past workshops hide automatically.

## 3. Cards

Every card has the same shape, so a list can be scanned quickly.

- **Always visible:** category tag, name, deadline, award (or cost and pay, for programs), who it's for, a one-sentence summary, official link, last verified date.
- **Behind "See details":** requirements, longer notes.
- Keep the orange deadline bar.
- Time-sensitive notes stay visible near the deadline, never behind "See details." Example: Dr. Juan Andrade Jr.'s "Aplica con tiempo."
- In Spanish, use "aplicación" everywhere, not "solicitud." The only leftover is `application_in_english` in `src/i18n/es.json`.
- Hagan's card shows how long the text gets, so use it to test the new design.
- The sponsors' application links are saved in `research/batches/recheck-2026-12-23/report.md` for when the apply button comes back.
- Add automated tests for the card code, including a card with `null` in every field that allows it.

### Look and feel

Visual inspiration: the MELTS site (https://melts-cv7k.onrender.com/division/technology). Borrow the ideas, not its logo, artwork, text or exact design.

What to bring over:
- Rounded cards with a colored top edge and plenty of space inside.
- A small rounded category tag at the top of each card, with an icon.
- Key facts in their own small boxes: icon, short label, then the value in bold.
- Tabs as large rounded buttons, with the active one filled in.
- A bold, friendly heading style that stands apart from the body text.
- A save button in the card's top corner, once My List exists.

What stays ours:
- Royal purple, white and tangerine, and the orange deadline bar.
- The mountain ridge under the header.

Limits:
- Text must be easy to read against its background at every moment, including while the page loads. MELTS has trouble with this.
- Icons support the label and never replace it.
- No heavy background images, since most students are on phones. Fonts are self-hosted.
- One theme. No day and night switch.

The cards and tabs feature starts with two or three mockups for Ian to choose from, on phone and desktop, in English and Spanish.

## 4. Search, filters and Recommended

These are separate features. Keep them separate in the code and on the page.

### Search and filters
- A normal visit starts with no filters. Quiz answers never set them.
- Only the student turns a filter on or off.
- Active filters are always visible, with a "Clear all" button and a live result count.

### Recommended
- Uses the student's quiz answers to suggest entries. Example: a student who says they are Hispanic sees scholarships for Hispanic students.
- The tab does not appear until the quiz is taken. A "Find my matches" button on the Scholarships tab starts the quiz.
- It only suggests. It never hides or removes anything from the other tabs.
- Each suggestion says why it is there, such as "Matches your grade and field of study."
- Matching uses plain rules on verified data. It never says a student is eligible, only that an entry may fit.
- The quiz asks grade, GPA, SAT score, field of study, and optional background (such as Hispanic or first-generation). It does not ask where the student lives.
- Every quiz question can be skipped, and answers can be changed or erased at any time.

### Citizenship and TASFA
- The site never asks a student about citizenship, immigration status or TASFA. Not in the quiz, not in an account.
- Students can use optional filters that describe the scholarship, not the student: "Doesn't require U.S. citizenship" and "Accepts TASFA."
- Using these filters is never saved, never added to the page address, and never used by Recommended.

### When a page doesn't state something
- `null` means the official page doesn't say. `false` means the page explicitly says no.
- A filter must not treat `null` as a yes or a no. Show those entries in a separate "Not stated, check the official page" group.
- A filter must never hide an entry because its `residency` is `null`. APIA, Dr. Juan Andrade Jr., Army ROTC and El Paso Community Foundation have no stated rule about where a student lives.
- Exception: an entry with no stated minimum GPA stays in the normal results of the GPA filter, as `docs/frontend-rules.md` already says.

## 5. Data rules

- Every fact comes from the official page, with its URL recorded. Aggregators are only for finding names, never for facts.
- Missing information stays `null` and goes on a review list. Never guess.
- For each new or changed field, record the exact words from the official page so Ian can check it quickly.
- Claude re-checks entries against the official pages and reports discrepancies. Ian reviews those and approves the report.
- Only Ian decides an entry is verified. Claude writes a `last_verified` date only after he approves and gives the date.
- The validator must pass before anything merges.
- Spanish uses tú. Fresh agents check it, as the Spanish section of `CLAUDE.md` describes, and Ian sees only the problems and mismatches.

## 6. Privacy rules

- Now: no accounts, no tracking, and nothing about a student leaves their device.
- A future feature that sends anything, such as AI help or accounts, needs its own approved spec that lists exactly what is sent, and must tell the student before sending it.
- Quiz answers and saved entries stay in the browser on that device, with a clear "Erase my answers" button, because students share computers.
- `CLAUDE.md` allows on-device storage for the language choice now, and for quiz answers and saved entries once those specs are approved. The site's trust line must be updated in both languages when that ships.
- Accounts need both an approved spec and a change to `CLAUDE.md` that Ian makes.

### If accounts are added later
- The site must fully work without one.
- An account may hold quiz answers used by Recommended, plus saved entries. It never holds anything about citizenship or TASFA.
- Students can delete the account and everything in it.
- Before launch: check Texas and federal rules on accounts for minors with a qualified adult, and publish a plain-language privacy page.

## 7. Build order

0. **Repo setup.** Directory and `CLAUDE.md` changes in section 9.
1. **Tags and data fields.** One task, since all of it changes the schema. Built: Part 1 (the fields, checks and labels) and Part 2 (the tags, filled in from official pages). See `docs/features/tags-and-data-fields/spec.md`.
   - Still waiting for their 2027 rules, expected in January 2027: FirstLight and Hispanic Scholarship Consortium.
   - Replace the yes/no `citizenship_required` field, which cannot say "citizens only."
   - Add a minimum SAT field, and freshman and sophomore grade levels.
   - Lock the tag list, then fill in tags on existing entries from their official pages.
   - Make `scripts/check_i18n.py` fail when a tag has no label in either language file.
   - Make `scripts/validate.py` reject a bare `https://`, `NaN` as a number, and an `id` that ends in a line break.
   - Fix the README field notes that give `null` or an empty list a different meaning. Question 3 in section 10 has the answer.
2. **Cards and tab layout.**
3. **Dates.** See section 2.
4. **Search and filters.**
5. **Quiz and Recommended.** No account.
6. **My List.** No account.
7. **Programs.** Goes live once about 10 entries are verified.
8. **Accounts.** Only if Ian decides to add them. See section 6.
9. **AI help.** It may explain or answer questions. It never decides eligibility. See section 11.

Adding scholarships and programs runs alongside this in batches, once tags are locked.

## 8. How work gets done

- Each feature follows Ian's process: diagnosis note, spec, prompt, checkpoints, checks, sample review.
- New features stop after each step. Data batches stop once per batch.
- Ian does all git writes, except for the January and February 2027 opening check described in the Git section of `CLAUDE.md`.
- **How to user test:** 2 or 3 students outside Ian's usual circle, ideally need-based seekers, plus a Spanish reader, ideally a parent. Watch them without explaining the site.
- **Before a major launch:** an accessibility and speed check, and a short phone test list from Claude.
- **Code freeze:** only bug fixes right before a workshop.

## 9. Directory

New items are marked `+`. Everything else already exists and stays where it is.

```
CLAUDE.md                     working rules only, shorter than today
README.md
+ .claude/commands/           repeatable prompts, such as add-batch and recheck
+ docs/
+   overview.md               this file
+   schema.md                 every field, allowed values and validation rules
+   evidence-rule.md          how facts are sourced, and the review file format
+   frontend-rules.md         cards, language, accessibility
+   decisions.md              decisions already made
+   features/
+     <feature>/              one folder per feature, made when it starts
+       diagnosis.md          what's needed, why, files touched, how we know it's done
+       spec.md               exact behavior, rules and edge cases
data/
  scholarships.json           the live data, edited directly
+ programs.json               the Programs tab, with its own schema
+ workshops.json              Paso a Paso workshops for the Dates tab (not built yet)
research/
  candidates.json, rejected.md, v1-list.md, review/     kept as the audit trail
+ batches/<batch>/            one folder per batch; only report.md or evidence.md is committed
scripts/                      validate.py, test_validate.py, check_i18n.py
src/
  main.js, search.js, render.js, i18n.js, i18n/, styles
+ recommend.js                matching rules, no page code
+ quiz.js, saved.js           added when those features are built
tests/                        one test file per logic file
```

- `data/scholarships.json` stays the single source. Batch folders hold drafts and evidence, not a second copy of the live data. Only the final report or evidence file is committed, with every supporting quote and link. Raw agent files, progress files and drafts stay on Ian's computer.
- Leave the three existing scripts where they are. Moving them means editing all three workflows for no benefit yet. Use `scripts/checks/` and `scripts/build/` once there are more.
- `npm test` runs in the GitHub checks, so a broken search or filter cannot go live.
- Create folders only when there is something to put in them.

## 10. Decisions

### Answered (Ian, 2026-12-23)
- The second tab is called Programs, and holds things students apply to.
- Recommended does not appear before the quiz.
- The quiz asks grade, GPA, SAT, field of study and optional background. It does not ask where the student lives, because the site is for El Paso.
- No accounts for now. Revisit later.
- `data/scholarships.json` stays the one live file.
- Claude does re-checks. Ian reviews discrepancies.

### Answered (Ian, 2026-12-25)

These were the tags task's open questions. They keep their numbers because other files point to them. The full list is in [decisions.md](decisions.md).

1. **Citizenship field:** citizens only, citizens or permanent residents, not required, other rule, and `null` for not stated.
2. **New field of study and background tags:** none for now. The approved ones stay, even if unused.
3. **What a page doesn't say:** `null` means the page doesn't say. An empty list means the page says there is no restriction, and it needs a quote. `residency` and `application_language` also allow `null`. `cycle_status` keeps `unknown`.
4. **A page's exact citizenship rule:** `other_rule`, with the rule written in `requirements.other`. This fits APIA and Amazon. JFK stays `null`.
5. **`merit` and `need_based`:** `merit` when winners are chosen on grades, achievements or judged work. `need_based` when need is required or counts in choosing winners.
6. **"Two-year or four-year":** recorded as `associate` and `bachelor`.
7. **Open to some states:** `texas` when Texas students qualify, even if other states do too.
8. **A long list of allowed colleges:** link to it in `institutions_list_url`, and name only the El Paso-area colleges confirmed on it.

### Answered (Ian, 2026-12-26)
- A Dates tab lists scholarship deadlines, opening dates and Paso a Paso workshops, grouped by month. It is a list, not a grid.
- If a sponsor gives only a month, the tab shows the month and never guesses a day.
- Each workshop shows its date, time, place, who can come, a one or two sentence summary, and a sign-up link if there is one, in English and Spanish.
- Workshops get their own data file, `data/workshops.json`, separate from `data/scholarships.json`. Past workshops hide automatically.
- Dates is built right after cards and tab layout.

### Still open

Settle in the cards and tabs feature. Nothing from the card rules in `docs/frontend-rules.md` counts as dropped until Ian decides:

9. Do the requirement indicators (essay, recommendations, FAFSA/TASFA, citizenship) stay visible on the card, as `docs/frontend-rules.md` says, or move behind "See details," as section 3 says?
10. Section 3 doesn't mention the sponsor, the apply button, the cycle-status badge or the "Application in English" note, which `docs/frontend-rules.md` requires. Where does each one go?
11. One theme, or light and dark? Section 3 says one theme. The live site follows the phone's light or dark setting.
12. Which fonts? Section 3 says self-hosted, with a bold heading style. The live site uses the phone's own fonts.
13. One category tag, or a badge for each category? Section 3 says one tag. `docs/frontend-rules.md` says badges.
14. How long is the summary? Section 3 says one sentence. The README says one to three.

Settle in the search and filters feature:

15. Can a shared link carry filters? `docs/frontend-rules.md` allows it, and a normal visit starts with none. Citizenship and TASFA never go in a link.
16. Section 4 puts unstated facts in a separate "Not stated" group. `docs/frontend-rules.md` has no such group. How does it work for each filter?
17. `docs/frontend-rules.md` hides `closed_reopens` entries until a toggle is turned on. Section 2 says the tab holds every current scholarship, and section 4 says filters start empty. Does the toggle stay?
18. Is the citizenship filter called "citizenship not required" or "Doesn't require U.S. citizenship"?

Settle in the Dates spec:

19. How is a deadline stored when the sponsor gives only a month? `deadline` takes only a full date today. Any fix is a schema change. The opening-date half was answered on December 27, 2026: `opens_on` holds an exact opening day.
20. Do past scholarship deadlines hide automatically, as past workshops do?

## 11. AI help

Not started. It needs Ian's go-ahead and its own approved spec first. That spec must follow the rules below plus every other rule in `CLAUDE.md` and this file: privacy, data, Spanish and checks.

- Narrow the list to about 15 entries first, using the same logic as `src/search.js`. The AI sees only those entries.
- It recommends only from those entries and cites each one's `source_url`.
- It answers in the student's language and says plainly when nothing fits.
- It never decides eligibility.
- Never log the text of a question.
- Use App Check and a rate limit per IP address.
- Ian upgrades the Firebase plan, sets a hard budget alert, and puts the API key in Secret Manager. Claude never handles the key.
- Ian writes about 20 test questions with expected answers, including Spanish and mixed-language ones. The AI must pass them before any student sees it.
- AI help launches as a beta before it opens to everyone.

## 12. Future plans

Not being built now. Each needs its own approved spec first.

- Essay help
- Application tracking
- Automatic scholarship discovery. It always ends in a batch that Ian approves and never publishes on its own.

Also planned: Share the site with more El Paso-area schools.
