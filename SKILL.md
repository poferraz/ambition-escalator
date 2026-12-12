---
name: ambition-escalator
description: Escalate mundane, under-scoped, or routine AI tasks into higher-impact execution briefs without falling into vague hype or theatrical roleplay. Use when a user wants to push a prompt further, get field-leading rigor, reframe a deliverable around its real outcome, bring in cross-disciplinary methods, or design an upgraded prompt and external verification plan before executing.
license: MIT
---

# Ambition Escalator

Turn a baseline task into a higher-leverage, verifiable brief using Felix Rieseberg's three creative ambition levers (**Altitude**, **Depth**, **Range** — skipping **Speed**, which is simply doing the same task faster). Every run ends at a **human check gate** with an upgraded brief and an **outside-judge check** before any execution starts.

## 0. Pre-flight: Check Computer & Data Access

Before escalating, inspect or ask what execution environment exists:
- Can the model run commands and install tools/software?
- Can it reach the **rawest underlying data** (logs, databases, source files, APIs, MCP connectors) rather than pre-digested summaries?

"All the ways in which I describe ambition require the model to have a computer with the ability to install software and access to all kinds of relevant data (either using MCP connectors or other means)." (rieseberg-2026 page 7)

If raw data or runnable tools are missing, **flag that workflow gap explicitly** in the brief. Escalating without access collapses into guesswork or roleplay.

## 1. Diagnose the Baseline & Pick 1–2 Levers

Identify what the user is currently asking for (usually a narrow task, a template fill, or a Speed request). Choose **at most 1–2 primary levers** that fit the problem; do not dump all three blindly:

| Lever | Use when | Skip when | Load only |
|---|---|---|---|
| **Altitude** | You want an ultimate business/system outcome, have meetings to discuss it, or repeat the task | Purely creative or exploratory craft | [references/altitude.md](references/altitude.md) |
| **Depth** | A single task needs top-practitioner rigor, real tools, raw-data checks, or bold targets | The bottleneck is solving the wrong problem | [references/depth.md](references/depth.md) |
| **Range** | The ask is trapped inside one artifact noun or narrow discipline | Only one specialized technical fix is needed | [references/range.md](references/range.md) |

## 2. Escalate Using Loaded Playbooks Only

Read only the selected playbook(s) in `references/`. Enforce two non-negotiable guardrails across every lever:
1. **Methods, never personas:** Ask for what a specialist *does* (tools, queries, checks), never to *write like* a character.
2. **Outside judge required:** Never ask a model to grade its own work. Always name an external runnable test, holdout dataset, benchmark, or human review ritual.

## 3. Forge the Brief & STOP at the Check Gate

Load [references/brief-template.md](references/brief-template.md) and present the 6-part **Escalated Brief**:
1. Baseline ask vs. escalated target (naming the lever(s) used)
2. Raw inputs & workflow plumbing required
3. Expert instruments / cross-field methods to run (no roleplay)
4. Rewritten execution prompt
5. **Outside-Judge Verification Plan**
6. **Check Gate:** Stop here. Ask the user to approve, adjust the rung, or supply missing access before running any tools or subagents.

## Provenance & Extending This Bundle

This skill is backed by a quote-verified ICM Knowledge Bundle in [AGENTS.md](AGENTS.md) and mapped in [plans/ambition-escalator-skill.md](plans/ambition-escalator-skill.md). Do not read `sources/raw/` during normal skill runs; consult [concepts/_index.md](concepts/_index.md) or [claims/_index.md](claims/_index.md) only if provenance is questioned.
