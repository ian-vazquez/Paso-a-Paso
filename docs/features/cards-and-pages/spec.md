# Cards and scholarship pages: spec

Status: Decisions and key characteristics settled by Ian on December 30, 2026. One question is left in section 10.
Goes in the repo at `docs/features/cards-and-pages/spec.md`.
Design: "Scholarship cards and pages" mockup, page A. Tabs aren't part of this feature, because only one tab has content today.

## 1. The card

From top to bottom:

1. **Sky picture** with a white badge: "8 days left", or "Opens January 15" before it opens.
2. **Orange deadline bar:** "Due January 5". With no deadline: "Check the official page for dates."
3. **Tags:** Need-based, Merit, First-generation, El Paso / regional. Need-based comes first and is the darkest. `demographic` and `field_specific` never show here.
4. **Award** in large type, with one small line under it if needed.
5. **Facts line:** grade, GPA, SAT if there is a minimum, then the key characteristic.
6. **Name.**
7. **Heads-up lines:** limits, big commitments and closing time.
8. **Sponsor and last verified date.**

- The whole card opens the scholarship's page. It is one link, and its name for screen readers is the scholarship's name.
- There is no official link, apply button or summary on the card.
- A fact we don't have is left out. No empty rows.
- The Spanish notes ("La aplicación está en inglés", "Traducción en revisión") move to the full page.

### The sky

| Days until the deadline | Sky |
|---|---|
| 0 to 7 | Blazing orange |
| 8 to 21 | Soft peach |
| 22 or more, or no deadline | Pale lilac |
| Not open yet, with an exact opening date | Night |

- It is one drawing made in code, not an image file. It is decoration, so screen readers skip it, and the badge always says the same thing in words.
- Days are counted with the student's own calendar day, the same way `src/search.js` already opens and closes entries. The two can never disagree.
- 1 day: "Due tomorrow" / "Vence mañana". 0 days: "Due today" / "Vence hoy".

### Which scholarships get a card

- An `upcoming` entry gets a card only when the sponsor has given an exact opening date. With only a month, it stays hidden until a person confirms it opened or adds the date. This replaces the December 27 rule that showed it until the month ended. `docs/schema.md`, `docs/decisions.md` and the validator's warning change with it.
- A fact shows only once on a card. If the key characteristic says it, the heads-up lines don't.

## 2. The scholarship page

From top to bottom: "All scholarships" link, sky banner, name, sponsor, tags, award, fact boxes, "Know this first", then the sections. The deadline and the "Official page" button sit in a side panel on a computer, and near the top on a phone.

- **Fact boxes:** grade, minimum GPA, minimum SAT and the key characteristic. Unknown ones are left out.
- **Know this first:** the same heads-up lines as the card.
- **Sections**, always in this order. Empty ones are left out:

| Key | English | Spanish |
|---|---|---|
| `awards` | What it can get you | Qué becas puedes recibir |
| `dates` | Key dates | Fechas clave |
| `who_can` | Who can apply | Quién puede aplicar |
| `who_cannot` | Who can't apply | Quién no puede aplicar |
| `where` | Where you can use it | Dónde puedes usarla |
| `send` | What you send | Qué tienes que enviar |
| `rules` | Rules to know | Reglas importantes |
| `extra_money` | Room, board and other extra money | Alojamiento, comida y otros gastos |

- The opening date and deadline fill "Key dates" by themselves. The known yes/no requirements, such as the essay or FAFSA, fill "What you send", using today's labels.
- "There may be more required application steps than those listed here." always shows under "What you send", even when nothing else is there.
- The college list link shows under "Where you can use it" when there is one.
- The page keeps the last verified date, "See an error? Let us know", and both Spanish notes.

## 3. Links

- Each page lives at `/scholarships/<id>/`, such as `/scholarships/hagan-scholarship-2027/`. An `id` never changes, so neither does the link.
- The build makes one small file per scholarship with its own title and description, so a link sent by text shows the scholarship's name. This uses a short script and no new dependency.
- Links are never tracked, and nothing about the student goes in the address.
- The Back button returns to the same place in the list.
- Switching language keeps the student on the same page.
- **Deadline passed:** the page still opens, with "This deadline has passed." / "La fecha límite ya pasó." at the top.
- **Hidden entry** (waiting for new dates): the page opens with "Dates not confirmed yet. Check the official page." / "Fechas aún sin confirmar. Revisa la página oficial."
- **Unknown address:** "We couldn't find that scholarship." / "No encontramos esa beca.", with a link to the list.

## 4. Data

New fields on every entry. All text is `{ en, es }`:

| Field | What it holds |
|---|---|
| `award_short` | The large award text, such as "Up to $60,000" |
| `award_note` | The small line under it. Can be empty |
| `key_fact` | The key characteristic. `null` until Ian approves one |
| `heads_up` | A list of up to 3 short lines: limits, commitments, closing time. Can be empty |
| `details` | A list of sections. Each has a key from section 2 and a list of lines |

`details` replaces `summary`, `requirements.other` and `notes`. `award_short` and `award_note` replace `amount_display`. Keeping both versions would mean fixing every fact twice.

This covers all 14 entries, because the hidden ones can come back in January. How the text moves is in section 5.

**The validator gives an error when:**

- a new field is missing, or a section key isn't in the table
- English text is empty in a field that is in use
- `heads_up` has more than 3 lines
- `citizenship` is `citizens_only`, `citizens_or_permanent_residents` or `other_rule`, and `heads_up` is empty
- `citizenship` is `other_rule` and `details` has no `who_can` line

It gives a warning when an entry students can see has no `key_fact`, or when a key fact is longer than 45 characters in English.

### Approved key characteristics (Ian, December 30, 2026)

| Entry | English | Spanish |
|---|---|---|
| Taco Bell | No GPA or recommendation letters needed | No pide GPA ni cartas de recomendación |
| Amazon | For computer science or engineering degrees | Para estudiar ciencias de la computación o ingeniería |
| JFK | Only your essay is judged | Solo se evalúa tu ensayo |
| APIA | All ethnic backgrounds welcome | Para estudiantes de cualquier origen étnico |
| Army ROTC | 8-year Army commitment if you accept | Compromiso de 8 años en el Ejército de EE. UU. si la aceptas |
| UTEP | One application for many scholarships | Una sola aplicación para muchas becas |
| El Paso Community Foundation | Many limited to certain high schools | Muchas son solo para estudiantes de ciertas preparatorias |
| Hagan | Parents' 2025 income: $125,000 or less | Ingresos de los padres en 2025: $125,000 o menos |

All other entries get `null`. The Spanish lines still go through the two Spanish checks.

APIA also gets a heads-up line, because its brochure states a special focus: "Special focus on Asian and Pacific Islander students." / "Se enfoca especialmente en estudiantes de origen asiático o de las islas del Pacífico." Its citizenship rule stays as its own line.

Hagan's 240 hours of paid work becomes a heads-up line, because the hours start counting January 1.

## 5. Moving the text without losing accuracy

**Rules**

- Move sentences word for word. Split one only when its parts belong under different headings.
- If a sentence has to be reworded to stand alone, show Ian the old and new text. Don't apply it until Ian approves.
- No new facts, and nothing is dropped. A repeated sentence may be kept once, if both copies say exactly the same thing.
- An exception stays with its rule. For example, "Terry and Loya are only for Texas residents who are U.S. citizens or permanent residents" can't be separated from what it limits.
- The heading can't change the meaning. A rule for finalists says "finalists," and a rule for one award names that award.
- `award_short`, `award_note` and `heads_up` are new, shorter wording. Ian approves each one, and each has its quote, or Ian's own reading, in the evidence file.
- If an old sentence looks wrong or has no proof in the evidence files, stop and tell Ian. Don't fix it during the move.

**Checks, in this order**

1. **A map.** `text-map.md` in the batch folder lists every old sentence in English and Spanish, and where it went. Nothing may be left without a place.
2. **A script.** For each entry and language, it compares every number, dollar amount, date, time and link in the old text with the new text. Any difference is listed.
3. **A blind reader.** A fresh agent gets only the new text and lists every rule, amount and date it finds. A second fresh agent does the same with only the old text. The two lists are compared.
4. **English against Spanish.** The two Spanish checks in `CLAUDE.md` run on all moved text, and each Spanish rule must be as strict as the English one.
5. **Against the proof.** A fresh agent compares the new text with the evidence files and reports any line without proof.
6. **Ian's sample.** Hagan, UTEP and one entry picked at random, shown old and new, side by side.

Every difference goes to Ian in one table. The old fields stay in the data until Part 3, so nothing is deleted before Ian has seen the new pages live.

## 6. Look

- Light only. Remove the dark styles and set `color-scheme` to `light`.
- Light purple page (`#ece3fa`), white cards, cream header, royal purple and tangerine as today.
- Gabarito for headings and Figtree for text, served from our own site with their license files. Each is named in one place in the CSS, so changing a font is a two-line edit.
- Three cards per row on a computer, one on a phone. Nothing overflows at 360 px in either language.
- Text contrast meets WCAG AA. Focus outlines are visible.
- No movement, so there is nothing to turn off for students who get motion sick.

## 7. Hosting

`firebase.json` gets one rule: pages under `/scholarships/` are always checked for a newer version, as the home page is today. No other setting changes.

## 8. Build in three parts

Each part is its own branch and merge, and the site works after each one. The missing rules go live first, on the branch `cards-and-pages-part-1`, along with this spec and the key characteristic report. That way, the text that moves is already complete.

1. **Data.** Branch `cards-and-pages-text`, made after `cards-and-pages-part-1` is merged. Add the new fields next to the old ones, and move the text as section 5 says. Students see no change.
2. **Cards and pages.** Branch `cards-and-pages-part-2`. The new look, the links and the hosting rule.
3. **Cleanup.** Branch `cards-and-pages-part-3`. Remove the old fields, and every mention of them in the docs, the README and `/recheck`.

The docs always change in the same part as the thing they describe: `docs/schema.md` and the README in Part 1, `docs/overview.md`, `docs/frontend-rules.md` and `docs/decisions.md` in Part 2.

The opening check must work with whatever fields are live, so its instructions are updated with Part 1 and again with Part 3.

## 9. Done when

- All six checks in section 5 are done for all 14 entries in both languages, and Ian has decided every difference they found.
- Every key characteristic matches Ian's final choice and has its quote in the evidence file.
- New Spanish passes both Spanish checks.
- Tests cover: a card and a page with `null` everywhere it is allowed, days left at 0, 1, 7, 8, 21 and 22, every page state in section 3, and every validator rule.
- All existing checks and the build pass, and a fresh agent compares the change to this spec.
- Ian does a quick phone look at the cards, the Hagan page and the UTEP page, in both languages.

## 10. Decisions (Ian, December 30, 2026)

1. **Page text is stored in sections**, as section 4 describes. This approves the schema change. Ian's condition: it must be accurate for everything, so section 5 applies in full.
2. **A scholarship's page still opens after its deadline**, with "This deadline has passed." at the top.
3. **The build makes one file per scholarship**, and `firebase.json` gets the one rule in section 7. This approves the hosting change.

With Ian's December 28 answers, these settle questions 9 to 14 in section 10 of `docs/overview.md`. The font answer (12) is temporary.

UTEP's top 25% rule stays only with the Excellence Scholarship.

Still open: what tag Hispanic Scholarship Consortium shows when it opens. Its only category is `demographic`, which has no tag on the card.
