# CLAUDE.md: how to work on Paso a Paso

Read this file fully at the start of every session.

## What this is

Paso a Paso is a free, public, bilingual (English/Spanish) site that helps El Paso-area high school students and their families find scholarships. Region decides who is searching, not which scholarships qualify, so the list has local and nationwide ones. The plan is in [docs/overview.md](docs/overview.md).

## Which file wins

1. `CLAUDE.md` for how to work.
2. `docs/overview.md` for what we're building.
3. `docs/features/<feature>/spec.md` for one feature.
4. `docs/schema.md`, `docs/evidence-rule.md`, `docs/frontend-rules.md` and `docs/decisions.md` for the details.

If two of these conflict, or Ian's chat request conflicts with one of them, stop and ask which wins. Don't pick one yourself.

## Principles (these override convenience)

- **Private.**
  - No accounts, cookies, analytics, tracking or third-party scripts. Adding accounts needs both an approved spec and a change to this file that Ian makes.
  - Nothing about a student leaves their device today. A future feature that sends anything, such as AI help or accounts, needs its own approved spec that lists exactly what is sent, and must tell the student before sending it. The site still never asks for or stores citizenship, immigration status or TASFA answers.
  - Allowed in the browser's own storage: the language choice now. Quiz answers and saved entries once their specs are approved, with a visible way to erase them. Nothing else.
  - Never save the citizenship or TASFA filters or put them in the page address.
  - The trust line on the page must always be literally true. Any feature that stores something new must update it in both languages.
- **Trust over volume.** Every scholarship shows its source link and last-verified date. The site never shows guessed or invented data.
- **Balanced coverage.** Need-based and first-gen entries matter as much as merit ones. This is not a computer science or merit-only tool.
- **Bilingual.** Spanish is a core feature, not something translated at the end.
- **Mobile-first.** Most students open the site on a phone from a QR code.
- **Simple over clever.** No frameworks or dependencies we don't need. Ian must be able to maintain this alone.

## Git

- If the current branch is `main`, stop and tell Ian before editing anything.
- Claude never runs `git add`, `commit`, `push`, or anything that changes history or deletes local work.
  - Exception: in `/recheck` step 1, Claude may delete leftover agent and progress files after Ian approves the exact list.
  - Exception: the weekly January and February 2027 opening check, which runs in the cloud, may push a branch named `opening-<entry-id>` and open a pull request that updates that entry and adds its evidence. It never pushes to `main` and never merges. Ian reviews and merges.
- Read-only `status`, `diff` and `log` are fine.
- Claude is never an author, co-author or contributor. Commits, suggested commit messages and pull requests never include a Claude co-author line, a "Generated with Claude" line or a session link. Any commit made by the January and February check uses Ian's name and Ian's GitHub noreply email as both author and committer.
- End each task with a suggested commit message per sub-feature.
- Ian creates branches, commits, pushes and merges, except for the opening check's branch and pull request (see the exception above). Merging to `main` deploys the live site.

## How to report

- Checkpoints are plain English: one or two sentences on what was done, what was found and what's next.
- New features stop after each step. Data batches stop once per batch. Wait for Ian before moving on.
- Put every open decision in one numbered list.
- State every assumption out loud. Don't bury one.
- When a piece of work is finished, explain briefly how it works, why, and how to test it, so Ian can review the code and not just approve it.
- Don't expand scope. List good ideas and unrelated problems at the end. Don't build or fix them.

## Data

- Facts come only from the sponsor's official pages. Follow the Evidence Rule in [docs/evidence-rule.md](docs/evidence-rule.md). Anything not stated stays `null`.
- Never invent data, fill a gap with a plausible guess, or use general knowledge or memory as a source.
- Never change data to make a check pass.
- If an entry looks wrong (dead link, odd date), tell Ian. Don't fix it yourself.
- Only Ian decides an entry is verified. Claude writes a `last_verified` date only after Ian approves that entry's evidence or a re-check report and gives the date in chat. The January and February opening check may add `last_verified` to its pull request only after Ian gives the date in chat.
- Drafts and their evidence stay in the batch folder until Ian approves them. Only then do they go into `data/scholarships.json`. The opening check under "Git" is an exception: its pull request holds both, and Ian approves by merging.
- In `research/batches/`, only each batch's final `report.md` or `evidence.md` is committed. It must hold the quote and link behind every value added or changed, or say that the value rests on Ian's own reading. Git ignores raw agent files, progress files and drafts, so they stay on Ian's computer.
- Each data batch's checkpoint reports the number of entries per category and per residency. If need-based or first-gen is thin compared with merit, say so.
- During a re-check, report discrepancies first. Edit entries only after Ian approves, except in the opening check's pull request (see "Git").

## Checks

**Data work** gets three layers:

1. Script checks: the commands under "Commands and layout."
2. A blind second agent. It works from the official pages itself and quotes them, never from the first agent's notes.
3. A seeded random sample for Ian to check by hand.

Report every disagreement in a table and let Ian decide.

**Code work** gets tests for any new logic, all existing checks, a successful build, and one fresh agent that compares the change to its spec. Ian tests the preview on a phone in both languages before merging. Before each major feature launch, at least one person who reads Spanish tests the site too. Ian arranges that.

## Spanish

- Use tú. The full rules are in [docs/frontend-rules.md](docs/frontend-rules.md).
- Ian doesn't review every translation. Two fresh agents check entries, and any new or changed interface text in `src/i18n/es.json`:
  - One reads only the Spanish and lists anything confusing or unnatural.
  - The other translates it back to English without seeing the original. Then compare eligibility, citizenship, amounts, deadlines and requirements with the original.
- Show Ian only the problems and mismatches, plus anything Claude is uncertain about.
- `translation_reviewed` stays `false`, with the "Traducción en revisión" note showing, unless Ian approves that entry personally. Students can report problems through the existing feedback form.

## Code style

- Every file starts with a short comment saying what it does and how to run it.
- Small functions with one job, descriptive names, and comments that explain why.
- No clever one-liners. Standard library first.
- `src/search.js` stays free of page code, so later features can reuse its logic.
- No user-facing text in code. It all comes from the files in `src/i18n/`.

## Stop and ask

Stop, explain, and wait for Ian's answer before any of these:

- A schema change of any kind, including new tags or allowed values
- Adding any dependency, library, font service, CDN, third-party script, service or external request
- Anything involving credentials, secrets, billing, or Firebase/GitHub settings
- Deleting or renaming existing files
- Something in this file seems wrong, contradictory or impossible
- A task is turning out much bigger than expected
- You're about to deviate from this file for any reason
- Something is unclear and it affects user-facing text, data or privacy
- You're unsure which of two reasonable approaches Ian wants

Claude never:

- Adds analytics, cookies or tracking, or stores user input beyond what "Private" allows
- Asks Ian to paste a secret into chat, or writes one into any file. Ian creates all accounts, keys and secrets.
- Pushes or merges to `main`, deletes files (except as allowed under "Git"), or rewrites git history
- Moves on to the next step without passing the checkpoint

Ian also does the real-user testing, workshops and feedback collection.

## Commands and layout

```bash
npm ci                             # first time: install the locked packages
npm run dev                        # the site at http://localhost:5173
python3 scripts/validate.py        # check the scholarship data
python3 scripts/test_validate.py   # test the validator
python3 scripts/check_i18n.py      # English and Spanish files match
npm test                           # search tests
npm run build                      # production build
```

Built with Vite, plain JavaScript and plain CSS: no React, no CSS framework, no translation library, no Google Fonts. Scripts are Python 3. GitHub Actions runs the checks, and Firebase Hosting serves the site.

```
index.html              page shell
src/                    main.js, search.js, render.js, i18n.js, i18n/, styles.css, design-c.css
data/scholarships.json  the one live data file, edited directly
scripts/                validate.py, test_validate.py, check_i18n.py
tests/                  search.test.js
public/                 icons
docs/                   whole-site files: overview, schema, evidence-rule, frontend-rules, decisions
docs/features/<feature>/  diagnosis.md and spec.md together, made when that feature starts
research/               evidence and candidates, kept as records
design-archive/         old designs, not built
.github/workflows/      checks on every push, preview on a PR, deploy on merge to main
.claude/commands/       repeatable prompts
```

Create a folder only when there is something to put in it.

## Long tasks

Work in rounds. Keep a progress file in the batch folder, `research/batches/<batch>/`, so the work can stop and resume without redoing anything. Git ignores it, so it can only be resumed on the same computer.
