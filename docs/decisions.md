# Decisions

## Answered at Checkpoint 1

1. **Exact workshop date:** November 17, 2026.
2. **Custom domain, or the default Firebase URL for v1?** Default Firebase URL for now.
3. **Unreviewed Spanish summaries:** ~~fall back to English~~ **Changed Nov 27, 2026:** show the unreviewed Spanish with a "Traducción en revisión — ¿ves un error? Avísanos" note linking to the feedback form. English fallback only when there is no Spanish text. Reflected in [frontend-rules.md](frontend-rules.md).
4. **Who is the Spanish reviewer?** Ian.
5. **Approve the starter tags for `fields_of_study` and `demographics`** — approved as listed in [schema.md](schema.md), with `military_connected` added to `demographics`.
6. **Site name:** Paso a Paso.
7. **Workshop year:** 2026.
8. **Custom domain or a second Hosting site?** Default Firebase URL. (Answered after Checkpoint 1.)
9. **Spanish register: `tú` or `usted`?** `tú` everywhere: casual, speaking to students. Applies to every string in `es.json` and every bilingual field in `scholarships.json`. (Answered Nov 19, 2026.)

## December 23, 2026

- `data/scholarships.json` is the one live scholarship file. It is edited directly and never built by combining batches. The Programs tab gets its own file when that feature is built.
- The second tab is called Programs.
- No accounts for now. Adding them needs both an approved spec and a change to `CLAUDE.md` that Ian makes.
- The site's address is https://pasoapaso.app. https://pasoapaso.web.app is the Firebase address for the same site and still works. This replaces answers 2 and 8 above.
- Draft entries stay in the batch folder until Ian approves them.
- A normal visit starts with no filters. Citizenship and TASFA filters never go in a link.
- The site never asks about citizenship, immigration status or TASFA. Filters about citizenship and TASFA describe the scholarship, not the student. Other filters, such as "my GPA", can describe the student.
- Quiz answers never set filters. They only feed the Recommended tab, which appears after the quiz.
- Claude does the re-checking. Ian reviews discrepancies and approves the report.
- The "Last verified" date stays visible on every card.
- Evidence for new batches goes in `research/batches/`. Older evidence stays in `research/review/`.
- Ian doesn't review every translation. Two fresh agents check the Spanish, including new or changed interface text, and Ian sees only the problems and mismatches. `translation_reviewed` stays `false` unless Ian approves that entry personally. This replaces answer 4 above.
- AI help, essay help, application tracking and automatic discovery are future plans. Each needs its own approved spec first.
- `docs/overview.md` is approved.

## December 25, 2026

Ian's answers for the tags and data fields feature. The exact rules are in its [spec](features/tags-and-data-fields/spec.md), and the questions are in section 7 of its [diagnosis](features/tags-and-data-fields/diagnosis.md).

1. **Citizenship field:** `requirements.citizenship` replaces `citizenship_required`. Its values are `citizens_only`, `citizens_or_permanent_residents`, `not_required`, `other_rule`, and `null` for not stated.
2. **`null` and empty lists:** `null` means the page doesn't say. An empty list means the page says there is no restriction, and it needs a quote.
3. **Application language:** agents check the forms. Ian says every form so far has been in English.
4. **School types:** two-year college means `associate`, four-year means `bachelor`, and vocational, trade or technical school means `trade_technical`.
5. **New tags:** none for now. A `certificate` degree type is parked, because few scholarships need it. Until then, a certificate program is mentioned only in the text.
6. **`merit` and `need_based`:** `merit` when winners are chosen on grades, achievements or judged work. `need_based` when need is required or counts in choosing winners. What counts as need comes from each sponsor's rules, never ours.
7. **Background tags aren't hard limits.** Tag a group when the scholarship is for it or focuses on it.
8. **SAT and grades:** `sat_min` is a total score from 400 to 1600. The new grades are `hs_freshman` and `hs_sophomore`.
9. **Scholarships open to some states:** no new value. Use `texas` when Texas students qualify, because the site is for El Paso.
10. **Long college lists:** `institutions_list_url` links to the sponsor's list. `eligible_institutions` names only the El Paso-area colleges confirmed on it. Look for more of those colleges.
11. **Last year's rules** never fill this year's fields.
12. **Two merges:** fields and checks first, then facts.
13. **Opening months:** Ian changes the January statuses by hand. The validator warns when an upcoming entry's opening month arrives.
14. **Validator gaps:** fix all four extra ones from the diagnosis.

## December 26, 2026

- A Dates tab lists scholarship deadlines, opening dates and Paso a Paso workshops, grouped by month. It is a list, not a grid.
- If a sponsor gives only a month, the tab shows the month and never guesses a day.
- Each workshop shows its date, time, place, who can come, a one or two sentence summary of what it's for, and a sign-up link if there is one, in English and Spanish.
- Workshops get their own data file, `data/workshops.json`. Past workshops hide automatically.
- Dates is built right after cards and tab layout.

## December 27, 2026

- A later filter must never hide an entry because its `residency` is `null`. `null` means the page sets no rule about where a student lives, not that El Paso students are left out.
- Deadline times are shown in El Paso time only, written "El Paso time" and "hora de El Paso." The sponsor's original time stays in the evidence.
- Entries with an exact opening date, `opens_on`, open by themselves on that day. This replaces answer 13 of December 25 for those entries. Entries with only a month still need a person to confirm they opened.
- An upcoming entry whose expected month ended without being confirmed is hidden from the site, and so is one with no opening date or month. It stays in the data and comes back once its data is updated. The validator warns for as long as it's hidden.

## Still open

See section 10 of [overview.md](overview.md).
