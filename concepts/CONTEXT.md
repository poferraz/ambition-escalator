# concepts - one idea per note, quote-verified

One job: distill each distinct idea from `sources/` into one self-contained note grounded in exact cited quotes.

## Inputs
- Working (this run): `../sources/` source card and its `raw/` file
- Reference (every run): `../_meta/schema.md`
- Reference (every run): `../_templates/concept.md`
- Reference (every run): `../_meta/keep-out.txt`

Do NOT load: `references/` playbooks or unrelated concepts unless linking under `## Related`.

## Process
1. Copy `../_templates/concept.md` to `{slug}.md` (kebab-case, one idea per file).
2. State the idea plainly in two or three sentences using only what the cited lines establish.
3. Under `## In their words`, include only verbatim substrings cited as `"verbatim line" (key page N)` or `(key pp N-M)`. Never drop a negation inside a `...` cut.
4. State the speaker's own limits and hedges under `## Where it stops`. Put any editorial reading under `## Note` marked as a proposal.
5. Rebuild the shelf index from the root: `python3 -I _tools/index.py concepts`.

## Outputs
- `{slug}.md` -> `concepts/`
- `_index.md` -> `concepts/`

## Check
Run `python3 -I _tools/links.py` and `python3 -I _tools/release_check.py --strict-public` from the root; when local raw files are present in `../sources/raw/` (see [../sources/raw/README.md](../sources/raw/README.md)), also run `python3 -I _tools/quotes.py --show-cuts`. A reviewer also checks three notes to verify paraphrases stay faithful to the speaker.
