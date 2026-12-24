# Decisions

## Answered at Checkpoint 1

1. **Exact workshop date:** November 17, 2026.
2. **Custom domain, or the default Firebase URL for v1?** Default Firebase URL for now.
3. **Unreviewed Spanish summaries:** ~~fall back to English~~ **Changed Nov 27, 2026:** show the unreviewed Spanish with a "Traducción en revisión — ¿ves un error? Avísanos" note linking to the feedback form. English fallback only when there is no Spanish text. Reflected in [frontend-rules.md](frontend-rules.md).
4. **Who is the Spanish reviewer?** Ian.
5. **Approve the starter tags for `fields_of_study` and `demographics`** — approved as listed in [data-format.md](data-format.md), with `military_connected` added to `demographics`.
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

## Still open

See section 10 of [overview.md](overview.md).
