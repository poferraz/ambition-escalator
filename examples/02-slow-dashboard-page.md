# Example 02 — Escalating a Slow Dashboard Fix

**Baseline prompt:** *Make our React analytics dashboard load in 5 seconds instead of 10.*

This example applies [SKILL.md](../SKILL.md) using [depth.md](../references/depth.md) and [range.md](../references/range.md), stopping at [brief-template.md](../references/brief-template.md).

---

## Escalated Brief

### 1. Baseline Ask vs. Escalated Target
- **Current baseline:** Cut React analytics dashboard load time from 10s to 5s.
- **Primary lever(s):** **Depth + Range** — 5s is still sluggish, and blaming React alone misses database queries, payload serialization, and browser paint waterfalls.
- **Escalated target:** Cut warm-cache interactive dashboard load (LCP / main-thread ready) to **under 200ms** on representative data, verified by an automated browser trace rather than local guesswork.

### 2. Raw Inputs & Workflow Plumbing Needed
- **Rawest sources:** Production-sized seed dataset, backend SQL query logs, Vite/Webpack bundle stats, and a real Chromium DevTools performance trace (HAR + CPU/network flamegraph).
- **Tools / software / access required:** Local dev/staging server, `psql` / `EXPLAIN ANALYZE`, Node bundle analyzer, and Playwright + Lighthouse CLI.
- **Missing access gaps (if any):** Verify whether a realistic anonymized seed database is available locally; optimizing against an empty dev table hides real query bottlenecks.

### 3. Instruments & Cross-Field Methods (No Roleplay)
- **Database performance engineer -> query plan & index analysis:** Capture actual API waterfall endpoints and run `EXPLAIN (ANALYZE, BUFFERS)` to eliminate N+1 queries, sequential scans, and unindexed aggregations.
- **Browser rendering engineer -> critical-path & bundle slicing:** Inspect Chrome DevTools trace JSON to remove render-blocking waterfalls, split heavy chart chunks, and pre-compute or stream above-the-fold series.
- **Red-team verification -> realistic throttling & cold cache:** Test under production-scale row counts and 4x CPU / Fast 3G throttling so optimizations do not rely on an empty table or warm localhost cache.

### 4. Rewritten Execution Prompt
> Treat a 200ms interactive dashboard load on representative production row counts as a solvable engineering target. Before editing code: (1) capture a baseline Chromium trace and network HAR against realistic seeded data; (2) run `EXPLAIN (ANALYZE, BUFFERS)` on every backend query triggered during initial render and inspect the client bundle composition; (3) test and reject our assumption about where the 10s delay lives using the trace numbers; (4) eliminate the top database, serialization, and main-thread bottlenecks in order until automated Playwright + Lighthouse measurements confirm sub-200ms interactive load (or document the exact physical floor measured in the trace if network RTT dominates).

### 5. Outside-Judge Verification Plan
- **Objective judge:** Automated Playwright timing script + Lighthouse CLI run against a production build with production-sized seeded data (3 repeated runs, median reported).
- **Pass condition:** Zero console/network errors, functional assertions pass for all dashboard charts, and median LCP / data-ready timing drops from baseline (`~10s`) to `<= 200ms` on local warm API or meets the exact trace-verified budget agreed at the gate.

### 6. Check Gate (Awaiting Approval)
Before running tools or subagents, confirm:
1. Does the `200ms` stretch target (measured on realistic seeded data) fit your priority, or should we separate cold-network first load from warm interactive load?
2. Can we run Playwright and `EXPLAIN ANALYZE` against a local seeded dataset?
3. Should I proceed with capturing the baseline trace first?
