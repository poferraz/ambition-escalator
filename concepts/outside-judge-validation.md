---
type: concept
description: Never rely on a model to grade its own work; require an external, runnable tool or objective check for immediate validation.
tags: [validation, verification, depth]
status: said by the speaker (rieseberg-2026 page 5)
---

# Outside judge validation

Models should not be asked to judge their own output. Rieseberg insists on external validation, ideally through a tool the model can execute directly to receive immediate objective feedback.

## In their words

- "Use an outside judge: Do not ask the model to judge itself. I assume that this will eventually be solved with increasing model intelligence, but in October 2026, I implore you to insist on outside validation. Ideally that’s a tool the model can run to get feedback immediately." (rieseberg-2026 page 5)

## Where it stops

- Rieseberg notes he expects future increases in model intelligence may eventually reduce this need, framing his strict insistence specifically around October 2026.

## Note

Proposal: pair this with held-out data checks (from [depth-expert-instruments](depth-expert-instruments.md)) and deterministic verifiers (tests, linters, benchmarks, schema validators) as the required exit gate of every escalated brief.

## Related

- [depth-expert-instruments](depth-expert-instruments.md), [altitude-outcome-abstraction](altitude-outcome-abstraction.md), [ambition-escalator-skill](../plans/ambition-escalator-skill.md)
