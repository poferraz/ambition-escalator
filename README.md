<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Ambition Escalator — Swiss Red-Pen Proof Sheet" src="assets/banner-light.svg">
</picture>

**Turn routine prompts into field-leading, externally verified execution briefs — zero roleplay.**

`ambition-escalator` is an agent skill and quote-verified [Interpretable Context Methodology (ICM)](AGENTS.md) knowledge bundle built from Felix Rieseberg's essay [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/). It diagnoses a mundane task, escalates it along **Altitude**, **Depth**, or **Range** (skipping *Speed*), and stops at a human check gate with a concrete **outside-judge test** before any code or subagent runs.

---

## 30-Second Before vs. After

Excerpted from [examples/01-weekly-metrics-update.md](examples/01-weekly-metrics-update.md) (see also [examples/02-slow-dashboard-page.md](examples/02-slow-dashboard-page.md)):

| | Baseline Prompt | Escalated Brief (**Altitude + Depth**) |
|---|---|---|
| **Ask** | Summarize our weekly CSV exports into a Monday metrics update. | Query 12 weeks of raw event and billing tables, separate real shifts from weekly variance, and surface the top 3 urgent decisions with for/against trade-offs. |
| **Inputs & Tools** | Pre-rolled CSV summary + markdown table | Read-only SQL / DuckDB + Python statistical checks (`scipy` / `statsmodels`) on raw rows |
| **Guardrail** | Model grades its own summary | **No self-judging:** run an assumption-falsification check on raw data |
| **Outside Judge** | Looks readable to the user | Deterministic replay script on 12 weeks + 2-week holdout (`<= 0.1%` SQL drift, flags regressions `>= 1` week earlier at `<= 10%` false-positive rate) |
| **Stop Point** | Writes the update immediately | **Pauses at Section 6 Check Gate** until you confirm raw-table access and desired rung |

---

## Quick Install

### Skills CLI (`npx skills`)

```bash
npx skills add poferraz/ambition-escalator
```

### Direct Clone (Antigravity, Codex, Gemini CLI, Claude Code)

Clone into your global skills directory so any compatible agent can discover `SKILL.md`:

```bash
# Antigravity, Codex, and Gemini CLI
git clone https://github.com/poferraz/ambition-escalator.git ~/.agents/skills/ambition-escalator

# Claude Code (native global skills folder)
git clone https://github.com/poferraz/ambition-escalator.git ~/.claude/skills/ambition-escalator
```

To use the repository directly as a standalone workspace, open it with your agent — `AGENTS.md`, `CLAUDE.md` (`@AGENTS.md`), and `GEMINI.md` (`@./AGENTS.md`) route automatically.

---

## How a Run Works

1. **Pre-flight access check** ([SKILL.md](SKILL.md)): verifies whether the model can run software and reach raw data (logs, SQL, APIs, MCP connectors). Missing access is flagged upfront rather than faked.
2. **Pick 1–2 primary levers** (never all three blindly):
   - **Altitude** ([references/altitude.md](references/altitude.md)): climb to the goal beyond the goal and remove manual handoffs (skipped for purely creative work).
   - **Depth** ([references/depth.md](references/depth.md)): run the 4-part Depth diagnostic, require real domain instruments, set specific hard targets, and test assumptions on raw data.
   - **Range** ([references/range.md](references/range.md)): replace deliverable nouns with outcome verbs and assemble production + red-team methods without persona roleplay.
3. **Outside judge required**: replaces model self-grading with an executable script, holdout split, benchmark, or review check.
4. **Stop at the 6-part Check Gate** ([references/brief-template.md](references/brief-template.md)): returns the upgraded brief and waits for your approval before running tools or subagents.

---

## Measured Context Footprint

Estimated via `bytes // 4` in [`_tools/release_check.py`](_tools/release_check.py) (target limit: `< 2,500` tokens per operational step, `< 8,000` tokens for the full concept bundle):

| Loaded Files | Estimated Tokens |
|---|---|
| `SKILL.md` (router only) | 939 |
| `SKILL.md` + `references/altitude.md` | 1,532 |
| `SKILL.md` + `references/depth.md` | 1,573 |
| `SKILL.md` + `references/range.md` | 1,553 |
| `SKILL.md` + `references/brief-template.md` | 1,371 |
| `plans/ambition-escalator-skill.md` + all 7 concepts | 5,975 |

---

## ICM Knowledge Bundle Map

| Path | Role | Link |
|---|---|---|
| `SKILL.md` | L0 operational skill entrypoint | [SKILL.md](SKILL.md) |
| `AGENTS.md` | L0 bundle catalog & routing | [AGENTS.md](AGENTS.md) |
| `references/` | L3 operational playbooks (loaded on demand) | [brief-template.md](references/brief-template.md) |
| `examples/` | Reproducible before/after escalations | [01-weekly-metrics-update.md](examples/01-weekly-metrics-update.md) |
| `concepts/` | 7 quote-verified idea cards | [concepts/_index.md](concepts/_index.md) |
| `claims/` | External facts checked before guidance | [claims/_index.md](claims/_index.md) |
| `plans/` | Route from concepts to the skill | [ambition-escalator-skill.md](plans/ambition-escalator-skill.md) |
| `sources/` | Source card + local-only raw verification guide | [sources/raw/README.md](sources/raw/README.md) |
| `_tools/` | `links.py`, `index.py`, `quotes.py`, `release_check.py` | [CONTRIBUTING.md](CONTRIBUTING.md) |

> **Copyright note:** Full third-party raw texts under `sources/raw/*.txt` are gitignored so this MIT repository never redistributes full copyrighted essays. See [sources/raw/README.md](sources/raw/README.md) to verify quotes locally with `_tools/quotes.py`.

---

## Verify Locally

```bash
python3 -I _tools/links.py
python3 -I _tools/release_check.py --strict-public
```

---

## Credits & License

- **Essay source:** Felix Rieseberg, [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) (13 October 2026). Short attributed excerpts in `concepts/` and `claims/` remain the property of the author.
- **Workspace architecture:** Interpretable Context Methodology (Van Clief & McDermott, `arXiv:2603.16021`, MIT).
- **Skill, scripts & docs:** [MIT License](LICENSE).
