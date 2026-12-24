# Evidence Rule (drafting entries from sponsor pages)
When Ian asks Claude to draft entries:
1. Sources: fetch only the entry's `source_url` and pages on the same sponsor domain linked from it (eligibility, FAQ, application pages). No aggregators, no search results, no memory.
2. Every non-null field must have a supporting quote copied verbatim from a fetched page, plus that page's URL. No quote → the field stays `null`. Reasoning from a quote ("Pell-eligible, so FAFSA is required") is NOT evidence — the conclusion must be stated on the page.
3. If a page can't be fetched (blocked, login, JavaScript-only), say so and leave that entry's fields for Ian.
4. Write the evidence to `research/batches/batch-N/evidence.md` (format below). Draft entries go in `research/batches/batch-N/drafts.json` with `last_verified: null`. They stay there until Ian approves them and gives a date. Only then do they go into `data/scholarships.json`.
5. Spanish text is drafted as usual and marked unreviewed.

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
