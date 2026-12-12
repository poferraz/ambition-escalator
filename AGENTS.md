# Ambition Escalator

Operational skill and quote-verified ICM Knowledge Bundle for turning mundane model asks into higher-altitude, expert-depth, cross-disciplinary briefs with an outside-judge check.

## Where things live

| Path | What it holds |
|---|---|
| `SKILL.md` | L0 operational skill entrypoint for escalating a user task |
| `references/` | L3 operational playbooks (`altitude.md`, `depth.md`, `range.md`, `brief-template.md`) |
| `sources/` | Raw immutable sources (`raw/`) and source cards |
| `concepts/` | One-idea-per-note concept cards, quote-verified against `sources/raw/` |
| `claims/` | External facts and anecdotes checked before entering operational guidance |
| `plans/` | Artifact routes mapping concepts to concrete deliverables |
| `_meta/` | Bundle schema, citation key aliases, and keep-out list |
| `_templates/` | Blank ICM note and contract templates |
| `_tools/` | Integrity scripts: `quotes.py`, `links.py`, `index.py` |

## Route by task

| If | Go to | Then |
|---|---|---|
| escalating a user task or prompt | [SKILL.md](SKILL.md) | stop at the brief + outside-judge check gate |
| adding a new essay or source | [sources/CONTEXT.md](sources/CONTEXT.md) | run `quotes.py`, `links.py`, `index.py` |
| browsing or tracing concepts | [concepts/_index.md](concepts/_index.md) | follow links; never read `sources/raw/` for tasks |
| verifying an external claim or example | [claims/_index.md](claims/_index.md) | check status before citing as fact |
| inspecting how the skill was built from concepts | [plans/_index.md](plans/_index.md) | read the mapped concepts only |
| checking bundle integrity | `_tools/release_check.py` & `_tools/links.py` | run `python3 -I _tools/release_check.py --strict-public`; run `python3 -I _tools/quotes.py --show-cuts` only after placing local raw sources per [sources/raw/README.md](sources/raw/README.md) |

## Invariant notes

- **Public-essay attribution:** This bundle curates public essays, so published authors and historical figures are named rather than anonymized; see [_meta/schema.md](_meta/schema.md).
- **Indexes are generated:** Never hand-edit any `_index.md`; rebuild with `python3 -I _tools/index.py sources concepts claims plans`.
