# Depth Playbook — Expert Instruments, Raw Data & Bold Targets

Backing concepts: [depth-expert-instruments](../concepts/depth-expert-instruments.md), [outside-judge-validation](../concepts/outside-judge-validation.md).

Use Depth when the goal itself is right, but the current approach stays at a surface layer (e.g., summary tables, generic prose, or accepted guesses) instead of matching top practitioners. Keep the task **deeper, not bigger** — do not inflate scope with unrelated deliverables.

## Escalation protocol

1. **Run the 4-part Depth diagnostic first:**
   > "I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I’m not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that." (rieseberg-2026 page 6)

2. **Swap vocabulary mimicry for real industry instruments:**
   - Notice when the model reaches for prose checklists or markdown summary tables where practitioners use SQL/databases, statistical models, profilers, formal verifiers, or simulation code.
   - Explicitly require those concrete tools and libraries.

3. **Set specific, audacious targets framed as solvable:**
   - Replace `'make it faster'` or modest tweaks (e.g., 10s -> 5s) with a sharp, hard target (e.g., 200ms) — grounded in goal-setting evidence that specific hard goals outperform `'try your best'`.
   - When the model claims a hard technical goal is impossible without exhausting real avenues, instruct it to treat the problem as solvable and keep testing hypotheses.

4. **Challenge inherited assumptions on raw data:**
   - Identify one team belief baked into the prompt (e.g., *we assume churn comes from onboarding*) and convert it into an adversarial test against raw logs, events, or traces.

5. **Push for new predictive knowledge & an outside judge:**
   - Where data allows, ask for a model or simulation calibrated on historical logs that uncovers an unknown leading signal and validates it on **held-out / unseen data**.
   - "Do not ask the model to judge itself. I assume that this will eventually be solved with increasing model intelligence, but in October 2026, I implore you to insist on outside validation. Ideally that’s a tool the model can run to get feedback immediately." (rieseberg-2026 page 5)
