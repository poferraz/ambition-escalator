# claims - external facts verified before artifacts

One job: verify external facts, citations, and statistics that concepts lean on before any operational brief or plan treats them as established.

## Inputs
- Working (this run): `../concepts/` notes containing external factual claims
- Reference (every run): `../_meta/schema.md`
- Reference (every run): `../_templates/claim.md`

Do NOT load: `references/` playbooks or `plans/` while verifying claims.

## Process
1. Copy `../_templates/claim.md` to `{slug}-claims.md`.
2. Record each external claim with its verbatim quote, linked concept, verification date/method, status (`verified`, `speaker's account`, `not checked`, or `needs the speaker`), and safe phrasing.
3. Keep the speaker's quote on its own line, separate from the verification verdict.
4. Keep `not checked` claims out of operational best-lines lists unless explicitly attributed as unverified source anecdotes.
5. Rebuild the shelf index from the root: `python3 -I _tools/index.py claims`.

## Outputs
- `{slug}-claims.md` -> `claims/`
- `_index.md` -> `claims/`

## Check
Run `python3 -I _tools/links.py` and `python3 -I _tools/release_check.py --strict-public` from the root (and `python3 -I _tools/quotes.py --show-cuts` when local raw sources exist); confirm every factual claim in `plans/` and `references/` matches its status here.
