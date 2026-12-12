# Example 01 — Escalating a Weekly Metrics Update

**Baseline prompt:** *Summarize our weekly CSV exports into a Monday metrics update.*

This example applies [SKILL.md](../SKILL.md) using [altitude.md](../references/altitude.md) and [depth.md](../references/depth.md), stopping at [brief-template.md](../references/brief-template.md).

---

## Escalated Brief

### 1. Baseline Ask vs. Escalated Target
- **Current baseline:** Summarize weekly CSV exports into a Monday status update.
- **Primary lever(s):** **Altitude + Depth** — Monday metrics reviews exist to surface anomalies and trigger resource or product decisions early (not to reformat pre-aggregated CSVs).
- **Escalated target:** Query raw event/billing tables to isolate statistically significant metric shifts, surface the top 3 urgent decisions with for/against trade-offs, and test an early-warning detector against the last 12 weeks of history.

### 2. Raw Inputs & Workflow Plumbing Needed
- **Rawest sources:** Raw product event logs, subscription/billing ledger, and support ticket timestamps (instead of pre-rolled weekly summary CSVs).
- **Tools / software / access required:** Read-only SQL / DuckDB / Python (`scipy`, `statsmodels` or `pandas`) running in a local or sandboxed shell, plus read access to the last 12+ weeks of event history.
- **Missing access gaps (if any):** Confirm whether the agent has direct SQL/DuckDB access to raw tables or only exported CSVs; if only CSVs exist today, flag wiring raw event export as a plumbing prerequisite.

### 3. Instruments & Cross-Field Methods (No Roleplay)
- **Data science / statistical process control -> runnable Python + SQL script:** Compute week-over-week shifts against 12-week rolling seasonality and confidence intervals rather than eyeballing markdown tables.
- **Assumption audit -> raw-data falsification check:** Test the team's standing hypothesis (for example, whether retention drops stem from onboarding vs. a specific plan cohort or release).
- **Decision framing -> 3-item action brief:** Convert validated shifts into the three most urgent decisions with explicit options and counter-arguments.

### 4. Rewritten Execution Prompt
> Do not summarize the weekly CSV into a status table. Before writing any update: (1) connect to the raw event and billing tables for the last 12 weeks; (2) use SQL/DuckDB and Python statistical checks to separate signal from normal weekly variance and test whether our assumed cause reproduces in the raw rows; (3) identify the three most urgent decisions leadership should make this week, with concrete for/against arguments backed by cohort numbers; (4) run an external replay script showing whether an automated weekly threshold check would have flagged our last major drop earlier than the Monday summary.

### 5. Outside-Judge Verification Plan
- **Objective judge:** Deterministic Python/SQL backtest script executed against the past 12 weeks of historical logs (plus a held-out recent 2-week window).
- **Pass condition:** Every reported metric matches SQL query output within `0.1%`, the backtest script flags known historical regressions at least 1 week earlier without exceeding a `<= 10%` false-positive alert rate, and all script checks exit `0`.

### 6. Check Gate (Awaiting Approval)
Before running tools or subagents, confirm:
1. Does this escalated rung match what you actually want next?
2. Do we have direct read access to the raw event and billing tables listed in Section 2?
3. Should I proceed with this brief, adjust a rung, or keep only Rung 1 (raw-data diagnosis + 3 decisions)?
