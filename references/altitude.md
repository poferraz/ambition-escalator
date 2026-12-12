# Altitude Playbook — Outcome Abstraction & Workflow Plumbing

Backing concepts: [altitude-outcome-abstraction](../concepts/altitude-outcome-abstraction.md), [outside-judge-validation](../concepts/outside-judge-validation.md).

Use Altitude when the current prompt is your best guess at an intermediate step toward a bigger outcome — especially if teams are holding meetings to review the output.

## When to skip

- **Creative endeavors:** "The altitude approach works best if you really are after some ultimate outcome; it works less well for creative endeavors." (rieseberg-2026 page 4)
- **Unbounded autonomy:** Avoid vague leaps like `'go make money'` without concrete feedback loops and intermediate verifiable mechanisms.

## Escalation protocol

1. **Ask for the goal beyond the goal:**
   > "To be more ambitious in altitude, ask yourself — what do you want to happen next? What’s the goal beyond the goal?" (rieseberg-2026 page 3)
   - Task layer: *Fix this crash* / *Fill this QBR slide template*.
   - Outcome layer: *Keep the app crash-free* / *Catch problems early so leadership moves money and people to the right places*.

2. **Climb the 3-rung Altitude ladder** (offer the user the next viable rung, or a parallel shadow run):
   - **Rung 1 — Full diagnosis:** Stop merely filling templates; give the model broad business/system data to explain what changed, why, and what to do.
   - **Rung 2 — Decision framing:** Surface the top three urgent decisions with concrete directions and for/against arguments.
   - **Rung 3 — Mechanism redesign + historical shadow test:** Design a better continuous mechanism than the periodic ritual, prove on historical records it would have caught issues earlier, and run it beside the legacy process.

3. **Specify the workflow plumbing needed to remove manual loops:**
   - What raw telemetry or issue feeds must the model fetch automatically?
   - What mapping connects artifacts to source state (e.g., app version -> git commit)?
   - What real execution environments (OS targets, staging runners, test harnesses) must it reach to reproduce and verify fixes independently?

4. **Anchor the outside judge:**
   - Name the concrete historical replay, parallel shadow-run comparison, or live regression harness that proves the higher-altitude workflow actually catches issues sooner or prevents regressions.
