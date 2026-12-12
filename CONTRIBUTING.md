# Contributing

This repository is both a runnable agent skill (`SKILL.md` + `references/`) and an **ICM Knowledge Bundle** (`sources/`, `concepts/`, `claims/`, `plans/`).

## Adding a New Essay or Source

1. Place your local raw text inside `sources/raw/` (note: `sources/raw/*.txt`, `*.pdf`, and `*.md` except `README.md` are gitignored so third-party full texts are never committed).
2. Add a citation key alias in `_meta/sources.txt` if needed.
3. Copy `_templates/source.md` to `sources/<slug>.md` and log citation rules, transcription fixes, and gaps.
4. Extract one idea per file into `concepts/<slug>.md` using `_templates/concept.md`, citing exact substrings as `"verbatim line" (key page N)`.
5. Verify external factual claims in `claims/<slug>-claims.md` using `_templates/claim.md` before referencing them in operational playbooks.
6. Update `plans/ambition-escalator-skill.md` and `references/` only after claims are checked.

## Required Checks Before Any PR

Run from the repository root:

```bash
python3 -I _tools/index.py sources concepts claims plans
python3 -I _tools/links.py
python3 -I _tools/release_check.py --strict-public
```

If you have local raw files in `sources/raw/`, also run:

```bash
python3 -I _tools/quotes.py --show-cuts
```

Every `_index.md` is script-generated — never hand-edit index files.
