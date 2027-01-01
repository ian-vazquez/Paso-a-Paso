# Cards and scholarship pages: diagnosis

Status: Updated December 30, 2026 with Ian's answers.
Goes in the repo at `docs/features/cards-and-pages/diagnosis.md`.
Based on `main` at commit `b290420`.

## The problem

- **Cards are too long.** After the tags feature, each card holds everything we know. Hagan's text is 223 words in English and 321 in Spanish. Army ROTC is 166 and 228, and UTEP is 152 and 217. Students have to scroll past all of it to compare scholarships.
- **The type is hidden.** The cards don't show whether a scholarship is need-based or merit. A student finds out only by reading.
- **There is nothing to share.** The site is one page, so a student or counselor can't send a link to one scholarship.
- **The text has no parts.** Everything sits in three blocks: `summary`, `requirements.other` and `notes`. Code can't put it under headings such as "Who can apply" without the data saying what each sentence is.

Accuracy is not the problem. Nothing true may be lost to make a card shorter.

## What Ian decided (December 28, 2026)

- Short cards, each opening a full page for that scholarship, with its own link.
- Design A: a sun over the Franklin Mountains. The closer the deadline, the brighter the sky.
- The card shows the award, grade, GPA, one key characteristic, type tags, limits, sponsor and last verified date.
- No summary sentence on the card, and no official link on the card. The link is on the full page.
- No "Demographic-specific" tag on the card.
- Light mode only, on a light purple background.
- Gabarito and Figtree for now. The fonts may change.

On December 30, 2026, Ian also said yes to:

- storing each scholarship's text in sections, as long as everything stays accurate
- keeping a scholarship's page open after its deadline, with a clear message
- one small file per scholarship, and one new hosting rule

## Files this touches

| File | Why |
|---|---|
| `data/scholarships.json`, `docs/schema.md` | New fields for the card and the page |
| `scripts/validate.py`, `scripts/test_validate.py` | Checks for the new fields |
| `src/render.js`, `src/main.js`, `src/search.js`, `src/i18n/` | Cards, pages, links, days left |
| `src/styles.css`, `src/design-c.css`, `index.html` | New look, dark mode removed |
| `vite.config.js` (new) | One file per scholarship at build time |
| `firebase.json` | Keeps the new pages from going stale |
| `public/fonts/` (new) | Font files served from our own site |
| `tests/` | Tests for cards, pages and links |
| `docs/overview.md`, `docs/frontend-rules.md`, `docs/decisions.md`, `README.md`, `.claude/commands/recheck.md` | They describe the old card and text fields |

## Risks

- **Moving the text can lose or change a rule.** This is the biggest risk. Section 5 of `spec.md` has six checks for it, and the old text stays in the data until Ian has seen the new pages live.
- **The January opening check edits these entries.** If the fields change, its instructions must change on the same day.
- **Old pages after an update.** Without a hosting change, a saved copy of a scholarship page could ask for files that no longer exist and show up blank.

## How we know it's done

See "Done when" in `spec.md`.
