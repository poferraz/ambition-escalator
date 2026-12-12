# plans - artifact routes through concepts

One job: map one deliverable's spine through `concepts/` and `claims/` without writing the deliverable prose inside the plan.

## Inputs
- Working (this run): `../concepts/` and `../claims/` notes selected for the artifact
- Reference (every run): `../_meta/schema.md`
- Reference (every run): `../_templates/plan.md`

Do NOT load: `sources/raw/` when planning an artifact; read concepts and claims instead.

## Process
1. Copy `../_templates/plan.md` to `{slug}.md`.
2. Define the audience's starting question, the single idea, and the observable exit capability.
3. Order the `## Spine` by linking relevant `../concepts/{slug}.md` notes with why each appears.
4. Copy verified verbatim lines from concepts under `## The speaker's best lines` and link `../claims/` checks.
5. List unresolved speaker/author decisions under `## Open` without inventing answers, then rebuild the index: `python3 -I _tools/index.py plans`.

## Outputs
- `{slug}.md` -> `plans/`
- `_index.md` -> `plans/`

## Check
Run `python3 -I _tools/links.py` and `python3 -I _tools/release_check.py --strict-public` from the root (and `python3 -I _tools/quotes.py --show-cuts` when local raw sources exist), and confirm the plan plus its linked concepts stay under 8,000 tokens.
