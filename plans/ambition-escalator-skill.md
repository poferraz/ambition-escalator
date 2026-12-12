---
type: plan
description: Route through Rieseberg's concepts and verified claims to power the ambition-escalator operational skill.
status: built
---

# Ambition Escalator Skill (from Rieseberg 2026)

**Arrives with:** A concrete, bounded, or mundane prompt ("make me a slide deck", "fix this crash", "rewrite this email", "summarize this table") and wants to push the model to much higher-impact work without drowning in vague hype or aimless roleplay.
**One idea:** Diagnose what kind of ambition is missing — **Altitude** (outcome abstraction), **Depth** (expert instruments on raw data + bold targets), or **Range** (cross-field methods without roleplay) — verify computer/data access, and stop at a concrete brief with an **outside-judge check**.
**Leaves able to:** Turn any routine task into an executable, non-roleplay brief anchored in raw materials, domain instruments, and an external verification tool, and decide at a human check gate before running it.
**Needs:** A task or prompt to escalate, plus clarity on what computer/tool/data access is actually available.

## Orientation (draft)

This skill translates Felix Rieseberg's October 2026 tutorial on model ambition into a lean, runnable escalation workflow. You provide a task and your available tools/data; it returns an upgraded brief and external validation test for your approval before anything executes.

## Spine

1. [four-types-of-ambition](../concepts/four-types-of-ambition.md): Opens with the pre-flight computer/data access check and the 3-lever triage (Altitude, Depth, Range; skipping Speed).
2. [altitude-outcome-abstraction](../concepts/altitude-outcome-abstraction.md): Powers `references/altitude.md` — moves up to the goal beyond the goal, flags workflow plumbing, and guards against creative-task misfit.
3. [depth-expert-instruments](../concepts/depth-expert-instruments.md): Powers `references/depth.md` — enforces real instruments over vocabulary mimicry, bold targets, raw-data assumption challenges, unseen-data prediction, and the 4-part rewrite prompt.
4. [outside-judge-validation](../concepts/outside-judge-validation.md): Anchors `references/brief-template.md` — requires every escalated brief to end with an external, runnable judge rather than model self-grading.
5. [range-verbs-and-crew](../concepts/range-verbs-and-crew.md): Powers `references/range.md` — reframes artifact nouns into outcome verbs and assembles production + adversarial red-team disciplines.
6. [anti-roleplay-methods-not-personas](../concepts/anti-roleplay-methods-not-personas.md): Enforces the guardrail inside `references/range.md` — convert crew members into concrete methods to execute, never persona voices.
7. [self-efficacy-ambition-hacks](../concepts/self-efficacy-ambition-hacks.md): Supplies the optional rationale for setting specific hard goals (backed by the verified Locke & Latham finding) rather than "try your best" framing.

## The speaker's best lines

- "To be more ambitious in altitude, ask yourself — what do you want to happen next? What’s the goal beyond the goal?" (rieseberg-2026 page 3)
- "When prompted to act like a professional, models often switch vocabulary without actually switching methods." (rieseberg-2026 page 5)
- "Do not ask the model to judge itself. I assume that this will eventually be solved with increasing model intelligence, but in October 2026, I implore you to insist on outside validation. Ideally that’s a tool the model can run to get feedback immediately." (rieseberg-2026 page 5)
- "I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I’m not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that." (rieseberg-2026 page 6)
- "Don’t ask the model to write like a short seller, ask it to do what a short seller does to research their position." (rieseberg-2026 page 7)
- "All the ways in which I describe ambition require the model to have a computer with the ability to install software and access to all kinds of relevant data (either using MCP connectors or other means)." (rieseberg-2026 page 7)

## Real thing to show

- The **Acme Inc QBR** 3-step escalation example (diagnosis -> three urgent decisions -> redesigning the review mechanism itself and testing it in parallel against historical data), plus the **crash-free apps** workflow plumbing example (crash reports + commit mapping + multi-OS test VMs).

## Claims to check before saying it

- [rieseberg-2026-claims](../claims/rieseberg-2026-claims.md), items 1–7 (`not checked` cultural anecdotes in item 7 are omitted from operational skill files).

## Open

For the speaker (only future sources can answer):

- Additional essays or follow-up examples on AI ambition that the user later decides to add to `sources/`.

For the author (decisions about evolving the skill):

- Real user tasks to capture as `examples/` once the skill has been tested in live sessions.
- Whether to add a second optional mode later that executes approved subagent crews immediately after the check gate.
