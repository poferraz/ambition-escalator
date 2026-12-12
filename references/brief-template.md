# Escalated Brief Template (Human Check Gate)

Always emit this exact 6-part structure at step 3 of [SKILL.md](../SKILL.md), then **stop and wait for user approval**. Keep phrasing concise and free of roleplay voice cues.

```markdown
## Escalated Brief

### 1. Baseline Ask vs. Escalated Target
- **Current baseline:** <what the user originally asked for>
- **Primary lever(s):** <Altitude | Depth | Range> (plus why chosen)
- **Escalated target:** <specific, hard, outcome-focused goal>

### 2. Raw Inputs & Workflow Plumbing Needed
- **Rawest sources:** <logs, databases, raw files, codebases — not summaries>
- **Tools / software / access required:** <CLI tools, compilers, statistical packages, MCP connectors>
- **Missing access gaps (if any):** <what must be wired up before execution>

### 3. Instruments & Cross-Field Methods (No Roleplay)
- <Field / Instrument -> concrete method or script to run on raw inputs>
- <Red-team method (if applicable) -> concrete falsification test>

### 4. Rewritten Execution Prompt
> <Ready-to-run prompt asking for the rawest inputs, specific expert tools/methods, bold target, and external verification — no persona acting>

### 5. Outside-Judge Verification Plan
- **Objective judge:** <runnable test suite, holdout split, profiler/benchmark, historical replay, or external validator — never model self-grading>
- **Pass condition:** <exact measurable threshold or falsification check>

### 6. Check Gate (Awaiting Approval)
Before running tools or subagents, confirm:
1. Does this escalated rung match what you actually want next?
2. Do we have the raw data and tool access listed in Section 2?
3. Should I proceed with this brief, adjust a rung, or explore another lever?
```
