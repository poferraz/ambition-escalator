# Schema - the rules of this bundle

The closed set of note types, how quotes are cited, and what may never appear. When practice and this file disagree, reconcile the same day.

types: concept, plan, source, claim

Add `ask`, `story` or `reading` to this list only when someone will query them.

## Note types

| `type:` | Lives at | Carries |
|---|---|---|
| source | `sources/<slug>.md` | how to cite, errors and fixes, gaps, what stays out |
| concept | `concepts/<slug>.md` | one idea, the speaker's words, where it stops |
| plan | `plans/<slug>.md` | one artifact's route through the concepts |
| claim | `claims/<slug>.md` | claims to verify, lines to rework |

Every note's first heading is its title. A planned note that is not written yet is a stub: its frontmatter (`status: stub`, a one-line description) and its title. Links to it resolve from the first batch, and `_index.md` shows it as a stub until it is filled.

## Citations

`"verbatim line" (key page N)` or `"verbatim line" (key pp N-M)`. The key is the raw file's name without its extension, or a short name declared in `_meta/sources.txt` as `key = filename`. Position for a paged document is a page (`page 2`, `pp 3-4`); documents with standalone `Page 1`, `Page 2` lines are checked page-by-page by `_tools/quotes.py`. Paraphrase takes no quote marks. To omit words inside a quote, cut with `...` without dropping a negation or leaving a piece under two words; never swap a word inside the marks. `_tools/quotes.py` checks every quote.

## Privacy (documented public-essay exception)

By default in ICM bundles, people are described by role and never named. **Documented exception for this workspace:** this bundle curates **publicly published essays**, so published authors, researchers, and historical figures named in the public text are attributed by name rather than anonymized.

`_meta/keep-out.txt` remains active and enforced by `_tools/quotes.py` (whole-word matching outside `sources/raw/` and `_meta/`). If any private, client, or unpublished source is added later, add its sensitive names and embargoed terms to `_meta/keep-out.txt` immediately and follow strict role-only anonymization for those notes. PDF export tracking query parameters are stripped outside and inside `sources/raw/`.

## Naming

Slugs are kebab-case. One idea per file, and the filename is the idea. Links and `## Inputs` paths are relative and must resolve; never write absolute filesystem paths or `file:///` links. Each shelf has a `CONTEXT.md` (its contract) and an `_index.md` written by `_tools/index.py`.
