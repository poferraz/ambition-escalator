---
type: concept
description: Push models beyond expert vocabulary into real industry instruments, bold targets, raw-data assumption checks, and predictive simulations.
tags: [depth, methods, rigor]
status: said by the speaker (rieseberg-2026 pp 4-6)
---

# Depth: expert instruments, raw data, and unreasonable goals

Depth pushes a model to match top field practitioners in tools, data, and rigor rather than merely adopting their vocabulary. Rieseberg pairs five techniques: insisting on real industry instruments (databases and statistical models instead of markdown tables), setting seemingly unreasonable goals framed as solvable, testing inherited assumptions adversarially against raw data, building simulations to discover new predictive signals on unseen data, and using an outside judge. He captures this in a four-part prompt that surfaces what top professionals would do, what rawest material and specific tools they would use, and how an external check verifies the result before rewriting the prompt.

## In their words

- "Being ambitious in depth means pushing the model to use the tools, techniques, media, and knowledge employed by the best professionals in the field — and to keep pushing until even those people might learn something new from your work." (rieseberg-2026 page 4)
- "When prompted to act like a professional, models often switch vocabulary without actually switching methods. To work on our problem with depth, we need to use the same tools as the best data scientists and statisticians. When Claude reaches for markdown tables, insist on the use of databases and statistical models." (rieseberg-2026 page 5)
- "Pick unreasonable goals and tell the model that they’re very reasonable: You need your website to load in 5s instead of 10s? Ask for 200ms. Does something seem impossible to the model? Reiterate that it’s very much solvable, it just needs to keep going." (rieseberg-2026 page 5)
- "Give the model access to the raw information and data and ask it to adversarially check assumptions. 'We believe churn is an onboarding problem. Try to reproduce that from the raw data.'" (rieseberg-2026 page 5)
- "Build a simulation of our customers that reproduces the last year from our logs. Then find the earliest signal of churn we don’t know about yet, and show it predicts on data it has not seen." (rieseberg-2026 page 5)
- "I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I’m not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that." (rieseberg-2026 page 6)

## Where it stops

- Deeper tasks require access to raw underlying data and real tools; working only on pre-digested summaries defeats the method.
- The goal is a deeper task, not a bigger one — expanding scope without changing instruments or raw inputs misses Depth.

## Note

Proposal: in operational skill runs, keep the distinction between Depth (harder rigor on one problem) and scope creep (adding tangential deliverables) explicit.

## Related

- [outside-judge-validation](outside-judge-validation.md), [four-types-of-ambition](four-types-of-ambition.md), [ambition-escalator-skill](../plans/ambition-escalator-skill.md)
