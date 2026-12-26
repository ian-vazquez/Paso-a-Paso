# Evidence Rule (drafting entries from sponsor pages)
When Ian asks Claude to draft entries:
1. Sources: fetch only the entry's `source_url` and pages on the same sponsor domain linked from it (eligibility, FAQ, application pages). No aggregators, no search results, no memory.
2. Every non-null field must have a supporting quote copied verbatim from a fetched page, plus that page's URL. No quote → the field stays `null`. Reasoning from a quote ("Pell-eligible, so FAFSA is required") is NOT evidence — the conclusion must be stated on the page. There are two exceptions, both explained below: school types, and proof of the application's language.
   - An empty list, `[]`, means the page says there is no restriction, so it needs a quote too. If the page doesn't say, use `null`.
3. If a page can't be fetched (blocked, login, JavaScript-only), say so and leave that entry's fields for Ian.
4. Write the evidence to `research/batches/batch-N/evidence.md` (format below). Draft entries go in `research/batches/batch-N/drafts.json` with `last_verified: null`. They stay there until Ian approves them and gives a date. Only then do they go into `data/scholarships.json`.
5. Spanish text is drafted as usual and marked unreviewed.

## School types: the one allowed conversion

When the page names a kind of school instead of a degree, record it in `degree_types` like this. Still record the quote.

| The page says | Record |
|---|---|
| Two-year college | `associate` |
| Four-year college | `bachelor` |
| Vocational, trade or technical school | `trade_technical` |

## Proof of the application's language

`application_language` needs one of these:

- a quote, such as Burger King's "English, Spanish or French"
- someone who opened the form and wrote down the date

Agents may open a form's public link. They never sign in or fill anything in. For the entries already on the site, if an agent can't see the form, the value stays `en` and the evidence file says it rests on Ian's statement of December 25, 2026 that every form so far has been in English. For a new entry with no proof, use `null`.

## Review file format (research/batches/batch-N/evidence.md)

Older batch files stay in `research/review/`.

```markdown
## dell-scholars
Pages fetched: <url1>, <url2>
| Field | Value | Quote | Page |
|---|---|---|---|
| gpa_min | 2.4 | "…exact words…" | <url> |
Left null (no quote found): renewable, interview, …
Couldn't fetch: (none)
```
