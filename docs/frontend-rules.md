# Frontend rules

If this file disagrees with [overview.md](overview.md), overview.md wins. The exception is anything on the "Still open" list in its section 10: the rule here stands until Ian decides. Citizenship and TASFA filters never go in a link, whatever is decided.

## Search and filters

- Text search over name, sponsor, and summary (in the current language)
- Filters:
  - category (multi-select)
  - "my GPA" (shows entries where `gpa_min` is null or at or below the entered GPA)
  - residency/district
  - degree type
  - "no essay required"
  - "citizenship not required"
  - "accepts TASFA"
- Sort: deadline soonest (default), amount highest
- Default view shows `open`, `rolling`, and `upcoming`, except `upcoming` entries that are hidden (see "When an `upcoming` entry opens" in [schema.md](schema.md)). A toggle also shows `closed_reopens`.
- Filter state may go in the URL query string (so links can be shared). It is never stored anywhere else.

## Result card must show

Name, sponsor, amount display, deadline or cycle-status badge, exact opening date if it has one and hasn't opened yet, category badges, key requirement indicators (essay, recs, FAFSA/TASFA, citizenship), summary, an "Application in English" note when `application_language` is `en` and the UI is in Spanish, **source link**, **"Last verified: [date]"**, and an apply button.

Facts we don't have are hidden on cards. There is no "Not listed" row. The one exception is a missing deadline: the card shows "Check the official page for dates."

## Bilingual rules

- No hardcoded user-facing strings. Every string comes from the i18n files.
- EN/ES toggle is visible in the header. Default is the browser language, falling back to English. The choice is saved to localStorage (language only).
- `<html lang>` updates when the language changes.
- **Unreviewed Spanish is shown (Ian, Nov 27, 2026; replaces the Checkpoint 1 English-fallback rule).** On a Spanish page, an entry's Spanish text is shown whenever `summary.es` is filled in, whether or not `translation_reviewed` is true. A card with `translation_reviewed: false` shows a small note: "Traducción en revisión — ¿ves un error? Avísanos", with "Avísanos" linking to Ian's feedback form (https://forms.gle/8bcxsvvMmJmQeHBJ7, new tab, `rel="noopener noreferrer"`). Only an entry with an empty `summary.es` falls back to English, with the note "Este resumen aún no está traducido, así que se muestra en inglés." This applies to the per-entry `summary`, `amount_display`, `requirements.other` and `notes` text, not to the UI strings in `es.json`.
- The EN/ES toggle is shown on every build, live site included. `ENGLISH_ONLY` in `src/main.js` is the off switch: set to `true`, it hides the toggle and renders English only.
- **Feedback link:** the footer shows "See an error? Let us know" / "¿Ves un error? Avísanos", linking to the same form in a new tab with `rel="noopener noreferrer"`. It is a plain outbound link only: no form embed, no scripts, and nothing is sent from the site.
- Spanish register is `tú` ([Open Decision 9](decisions.md)). Scholarship and sponsor names stay in English. FAFSA, TASFA, Pell (and similar acronyms) stay as-is, with a short Spanish explanation in parentheses on first use in each card. Translate only what the English says: eligibility and exclusion rules (citizenship, income caps, service obligations, GPA) must be exactly as strict in Spanish as in English.
- Always write "Ejército de EE. UU.", never "Ejército" alone, and name the country for any other military term, so no one thinks of the Mexican army.
- Test layouts with Spanish, which runs about 20–30% longer. Nothing may overflow or truncate badly.

## Quality bar

- Works well at 360px wide
- Accessible: semantic HTML, labels on every input, keyboard navigable, visible focus, WCAG AA contrast
- Fast: the whole site loads quickly on mobile data, with no heavy assets
- Empty state (no results) suggests loosening filters. It never shows a blank screen.
- Trust line visible on the page: "No account. No personal info stored." / "Sin cuenta. No guardamos tu información personal."
