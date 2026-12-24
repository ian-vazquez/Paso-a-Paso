# Phases 2026

Historical. The current plan is [docs/overview.md](../overview.md).

Section numbers below refer to the old CLAUDE.md, before December 23, 2026.

## Phases and checkpoints

At every checkpoint, post a summary in this format, then **stop and wait:**

```markdown
## Checkpoint N summary

Done: ...

How to test it: (exact commands / what to click)

Assumptions I made: ...

Decisions I need from you: ...

Your action items: ...

Parking lot: ...
```

### Phase 0 — Setup and schema (target: Sep 28 – Oct 3)

**Ian first:** create the GitHub repo and Firebase project, install the Firebase CLI, and add the deploy service-account key as a GitHub Actions secret. Tell Claude the Firebase project ID. Do not paste the key. **Claude:**

Done: the project is `scholarship-site-fd70f` and the secret the Firebase CLI created is **`FIREBASE_SERVICE_ACCOUNT_SCHOLARSHIP_SITE_FD70F`**. That is the name the workflows use.

- Scaffold the repo per section 3, with `firebase.json` configured for Hosting
- Set up the i18n helper plus starter `en.json`/`es.json`
- Write `validate.py` per section 4, plus the `validate.yml` workflow and the validation gate in the two `firebase-hosting-*.yml` workflows
- Create `data/scholarships.json` with **2 clearly fake example entries** (ids starting `example-`) that exercise every field, and a README section on how to add an entry
- Deploy a placeholder page through the pipeline to prove it works

**🛑 CHECKPOINT 1 — Schema lock.** Ian reviews the schema, enums, and validation rules, and answers the Open Decisions. After this, schema changes require a STOP.

### v1 — Workshop release (live by Nov 15, 2026, for the Nov 17 workshop)

One page with two sections: **"Open now"**, sorted by deadline (soonest first), and **"Opening soon"**. No filters, search, or sort controls in v1. The full schema in section 4 is kept unchanged, so the January 2027 filtered version reads the same data.

### Phase 1 — Data collection (target: Oct 1 – Oct 16) — mostly Ian

**Ian:** sources and verifies 40–60 entries, then adds them to the JSON himself (or pastes verified facts to Claude to format). **Claude:** only formats data Ian provides, drafts Spanish summaries (marked unreviewed), and runs validation. Reports category counts on request.

**🛑 CHECKPOINT 2 (~Oct 9) — Balance check.** Claude reports the count per category and per residency. If need_based and first_gen are thin compared to merit, Ian fixes that before continuing data entry.

### Phase 2 — Search UI (target: Oct 5 – Oct 18, parallel to Phase 1)

**Claude:** build everything in section 5 against the current data. Keep the filter logic in `search.js` as pure functions, with simple tests for it.

**🛑 CHECKPOINT 3 — Working build.** Ian tests on his phone in both languages. Claude supplies a short test checklist: filters, sorting, toggle, empty state, overflow in Spanish.

### Phase 3 — Polish and trust (target: Oct 19 – Oct 25)

**Claude:** accessibility pass, empty states, cycle-status handling, trust copy, performance check, README finalized. **Ian:** soft launch with 2–3 students outside his usual circle (ideally need-based seekers) and at least one Spanish-reading tester, ideally a parent. He watches them use the site without explaining it.

**🛑 CHECKPOINT 4 — Launch readiness.** Claude fixes only what the testers hit. Ian merges to `main`.

### Phase 4 — Workshop launch (Nov 17, 2026)

**Code freeze:** bug fixes only, no new features. Ian handles the QR code, poster, and a separate Google Form for feedback (the site itself stays stateless).

### Phase 5 — Maintenance (Nov – Dec)

**Ian:** monthly re-verification, 2027 cycle updates, new entries from feedback. **Claude:** a helper that lists stale entries (the validation warnings), plus small improvements Ian approves from the parking lot.

**🛑 CHECKPOINT 5 — Go/no-go on the AI layer.**

### Phase 6 — AI layer groundwork (winter) — do not start without Checkpoint 5

**Ian:** upgrade to the Blaze plan, set a hard budget alert, put the Claude API key in Secret Manager himself, and write ~20 test questions with expected answers, including Spanish and mixed-language ones. **Claude:**

- Python Cloud Function: receive the query, pre-filter to ~15 candidates using the same logic as `search.js`, then call Claude with only those candidates
- The prompt requires the model to recommend only from the candidates, cite `source_url`, answer in the user's language, and say plainly when nothing fits
- App Check plus per-IP rate limiting
- **No logging of query text**

**🛑 CHECKPOINT 6 — Must pass Ian's test set before any student sees it.**

### Phase 7 — AI beta then public (spring)

### Phase 8 — Optional later

Auto-discovery feeding a **review queue that Ian approves** (never auto-publish), embedding search if the list grows past a few hundred entries, and expanding to more El Paso schools.

## Out of scope for v1

AI chat · live scraping or auto-discovery · accounts or saved lists · essay help · application tracking (that's Ian's separate personal tracker, a different codebase) · analytics of any kind
