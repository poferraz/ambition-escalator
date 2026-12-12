# Range Playbook — Outcome Verbs, Diverse Crew & Anti-Roleplay

Backing concepts: [range-verbs-and-crew](../concepts/range-verbs-and-crew.md), [anti-roleplay-methods-not-personas](../concepts/anti-roleplay-methods-not-personas.md).

Use Range when the task is framed around a familiar format (`a deck`, `a report`, `a landing page`, `a script`) that locks thinking into one narrow discipline.

## Escalation protocol

1. **Replace the artifact noun with outcome verbs:**
   - Ask what the work must *cause* in the real world rather than what file format it produces.
   - Example: `'a quarterly review deck'` becomes `'getting busy people to believe a story about cause and effect, and to decide under uncertainty, in 30 minutes'` (see [range-verbs-and-crew](../concepts/range-verbs-and-crew.md)).
   - Let those verbs reveal adjacent fields (e.g., investigative journalism, narrative editing, motion/audio design, forensic accounting, 3D rendering).

2. **Assemble a high-stakes crew (production + adversarial red team):**
   - **Production specialists:** 2–3 fields that dramatically raise clarity, evidence quality, or medium fit (e.g., data analyst + investigative journalist + editor).
   - **Adversarial red team:** 1–2 skeptical disciplines paid to break weak arguments or find hidden flaws (e.g., short seller + forensic accountant, security pen-tester, hostile regulator).
   - Consider whether multi-agent or parallel subagent threads should execute distinct specialist workstreams cleanly.

3. **Enforce the Anti-Roleplay Filter (mandatory):**
   - "It is easy to accidentally engage in role play, which will make your transcript weirder without improving the actual outcome. Use this method to find fields and techniques. Don’t ask the model to write like a short seller, ask it to do what a short seller does to research their position." (rieseberg-2026 page 7)
   - Translate every crew role into a concrete `(Field -> Specific method/artifact to produce)` table before writing the prompt:
     - *Bad (persona):* Write in the skeptical voice of a short seller.
     - *Good (method):* Reconcile revenue claims against raw customer cohorts, list every falsifiable assumption, and test the strongest counter-thesis against raw logs.

4. **Name the outside judge:**
   - Specify how each specialist method will be checked externally (e.g., adversarial claim-vs-source audit, user comprehension timer, deterministic build/render check).
