# Paso a Paso: Overview Spec

Status: DRAFT, 2026-12-23. Ian approves this before any feature spec is written.
Location in the repo: `docs/overview.md`

This file holds only what is true across the whole site. Each feature gets its own folder, `docs/features/<feature>/`, with its diagnosis note and spec together. If a feature spec disagrees with this file, stop and ask Ian.

## 1. Goal

Help El Paso-area students find scholarships and programs they can really apply to, in English or Spanish, with facts checked against the official source.

It should be useful to every high school grade, not only seniors.

## 2. Tabs

| Tab | What it holds | When it appears |
|---|---|---|
| Scholarships | Every current scholarship | Now |
| Programs | Things students apply to: summer college programs, internships, competitions, dual enrollment | Once about 10 verified entries exist |
| Recommended | Entries from the other tabs that fit the student's quiz answers | Only after a student has taken the quiz |
| My List | Entries the student saved | When saving ships |

- No empty or "coming soon" tabs.
- Career information (salaries, job descriptions) is out of scope for now.

## 3. Cards

Every card has the same shape, so a list can be scanned quickly.

- **Always visible:** category tag, name, deadline, award (or cost and pay, for programs), who it's for, a one-sentence summary, official link.
- **Behind "See details":** requirements, longer notes, last verified date.
- Keep the orange deadline bar.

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
- They start empty on every visit. Quiz answers never set them.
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
- Exception: an entry with no stated minimum GPA stays in the normal results of the GPA filter, as `CLAUDE.md` section 5 already says.

## 5. Data rules

- Every fact comes from the official page, with its URL recorded. Aggregators are only for finding names.
- Missing information stays `null` and goes on a review list. Never guess.
- For each new or changed field, record the exact words from the official page so Ian can check it quickly.
- Claude re-checks entries against the official pages and reports discrepancies. Ian reviews those and approves the report.
- Only Ian decides an entry is verified. Claude writes a `last_verified` date only after he approves and gives the date.
- The validator must pass before anything merges.
- Spanish uses tú. Ian reviews any Spanish that Claude is unsure of.

## 6. Privacy rules

- Now: no accounts, no tracking, and nothing about a student leaves their device.
- Quiz answers and saved entries stay in the browser on that device, with a clear "Erase my answers" button, because students share computers.
- `CLAUDE.md` allows on-device storage for the language choice now, and for quiz answers and saved entries once those specs are approved. The site's trust line must be updated in both languages when that ships.
- Accounts would need a separate change to `CLAUDE.md`, made by Ian on purpose.

### If accounts are added later
- The site must fully work without one.
- An account may hold quiz answers used by Recommended, plus saved entries. It never holds anything about citizenship or TASFA.
- Students can delete the account and everything in it.
- Before launch: check Texas and federal rules on accounts for minors with a qualified adult, and publish a plain-language privacy page.

## 7. Build order

0. **Repo setup.** Directory and `CLAUDE.md` changes in section 9.
1. **Tags and data fields.** One task, since all of it changes the schema:
   - Replace the yes/no `citizenship_required` field, which cannot say "citizens only."
   - Add a minimum SAT field, and freshman and sophomore grade levels.
   - Lock the tag list, then fill in tags on existing entries from their official pages. Most are empty today.
2. **Cards and tab layout.**
3. **Search and filters.**
4. **Quiz and Recommended.** No account.
5. **My List.** No account.
6. **Programs.** Goes live once about 10 entries are verified.
7. **Accounts.** Only if Ian decides to add them.
8. **AI help.** It may explain or answer questions. It never decides eligibility.

Adding scholarships and programs runs alongside this in batches, once tags are locked.

## 8. How work gets done

- Each feature follows Ian's process: diagnosis note, spec, prompt, checkpoints, checks, sample review.
- New features stop after each step. Data batches stop once per batch.
- Ian does all git writes.

## 9. Directory

New items are marked `+`. Everything else already exists and stays where it is.

```
CLAUDE.md                     working rules only, shorter than today
README.md
+ .claude/commands/           repeatable prompts, such as add-batch and recheck
+ docs/
+   overview.md               this file
+   data-format.md            schema and allowed values, moved out of CLAUDE.md
+   frontend-rules.md         cards, language, accessibility
+   decisions.md              decisions already made
+   features/
+     <feature>/              one folder per feature, made when it starts
+       diagnosis.md          what's needed, why, files touched, how we know it's done
+       spec.md               exact behavior, rules and edge cases
+   archive/phases-2026.md    the old phase plan
data/
  scholarships.json           the live data, edited directly
+ programs.json               the Programs tab, with its own schema
research/
  candidates.json, rejected.md, v1-list.md, review/     kept as the audit trail
+ batches/batch-5/            from now on: candidates, evidence, progress
scripts/                      validate.py, test_validate.py, check_i18n.py
src/
  main.js, search.js, render.js, i18n.js, i18n/, styles
+ recommend.js                matching rules, no page code
+ quiz.js, saved.js           added when those features are built
tests/                        one test file per logic file
```

- `data/scholarships.json` stays the single source. Batch folders hold drafts and evidence, not a second copy of the live data.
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

### Still open (settle in the tags task)
1. Citizenship field: *suggested values are citizens only, citizens or permanent residents, not required, and not stated.*
2. Which new fields of study and background tags to add? *Suggested: only tags that at least one verified entry uses.*
