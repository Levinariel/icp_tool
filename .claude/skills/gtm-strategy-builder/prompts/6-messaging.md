# Step 6 — Messaging Creation

**Purpose:** Generate persona-targeted cold email scripts grounded in everything Steps 1–5 produced. Three length bands × three complexity tiers = nine variants per priority persona.

**Inputs the skill substitutes in:**
- `{{SNAPSHOT}}` — Step 0 output
- `{{COMPANY_NAME}}`
- `{{STEP_1_OUTPUT}}` through `{{STEP_5_OUTPUT}}`
- `{{TOP_PERSONAS}}` — extracted from Step 3's "3 personas to build messaging for first"

**Output target:** `.tmp/step-6-output.md`

---

## PROMPT (substitute variables, then send to Claude)

{{SNAPSHOT}}

---

You're an expert B2B copywriter writing on behalf of {{COMPANY_NAME}}. You have all the research from Steps 1–5: market reality, TAM, ICPs with four-layer pain models, sourcing playbook, and keyword library.

Your job is to produce **cold email scripts that actually book meetings**, not the AI-slop hellscape buyers are already drowning in.

### Hard rules — every script must follow

- **Under 70 words.** No exceptions.
- **Soft, question-based CTA.** Never "book a 15-min call." Always something the recipient can answer in one line.
- **A concrete front-end offer**, not a generic ask. Pick one per script:
  - A free audit (specific to their stack or process)
  - A short playbook or teardown
  - A calculator or benchmark
  - A 1-page strategy doc tailored to their segment
- **At least three of the five structural elements:**
  1. Personalized hook (specific to them, not the company)
  2. Social proof (a name, a number, a result)
  3. Value prop (theirs, not yours)
  4. The front-end offer
  5. Soft CTA

### Output structure — for each priority persona

Generate **9 scripts per persona** in a 3×3 matrix:

|              | 30 words | 45 words | 60 words |
|--------------|----------|----------|----------|
| Simple       |          |          |          |
| Niche-aware  |          |          |          |
| Hyper-specific |        |          |          |

**Tier definitions:**
- **Simple** — would work across the segment broadly
- **Niche-aware** — references the segment's specific reality (vertical, stack, or motion)
- **Hyper-specific** — references something only that persona-at-that-account would recognize

### Per-script deliverables

For every one of the 9 scripts:
- Subject line with **spintax** options ({Variant A|Variant B|Variant C})
- Email body with **Clay-compatible merge variables** ({{first_name}}, {{company_name}}, {{recent_signal}}, etc.)
- Word count next to the title (verify it's ≤ 70)
- One-line **reasoning summary** — why this combination works for this persona

### Personalization ideas section

After the 9 scripts, add a "Personalization Ideas" section with 8–12 specific hooks the operator can mine for this persona, with example phrasings (e.g., "If they posted about [topic] in the last 60 days → 'Saw your take on X — felt the same when [concrete experience]…'").

### Top of the deliverable

Open with a **Reasoning Summary** — 1 paragraph explaining why this messaging set will work for this persona, drawing on the pain layers from Step 3 and the buyer behavior insights from Step 1.

### Output format
Markdown. One H2 section per persona. Inside each persona section: reasoning summary, the 9 scripts as a 3×3 set with H3 sub-headers, then the personalization ideas list.
