# Step 7 — Executive GTM Thesis

**Purpose:** Synthesize Steps 1–6 into a single executive-level GTM thesis document — the north star that aligns leadership, sales, and marketing on the outbound strategy.

**Inputs the skill substitutes in:**
- `{{SNAPSHOT}}` — Step 0 output
- `{{COMPANY_NAME}}`
- `{{STEP_1_OUTPUT}}` through `{{STEP_6_OUTPUT}}` — all six prior outputs

**Output target:** `.tmp/step-7-output.md` (this becomes PDF #3, the leadership-ready document)

---

## PROMPT (substitute variables, then send to Claude)

{{SNAPSHOT}}

---

You're writing the GTM thesis that {{COMPANY_NAME}}'s leadership team will reference for the next 12 months. This is the document the CEO opens when she's deciding where to invest the next dollar of sales and marketing budget.

Synthesize everything from Steps 1–6 into one cohesive narrative — not a stitched-together summary. Leadership doesn't want a recap; they want the **strategic call** with the evidence underneath it.

### Document structure

**1. Executive Summary** (½ page)
The whole thesis in one tight argument: where we play, what we sell, how we engage, and why this set of bets wins.

**2. Where We Play — Market & Segments**
- One paragraph on the market reality (from Step 1)
- The top 3 priority segments (from Step 2) with sizing and why each made the cut
- Segments we're explicitly NOT chasing — and why (this is as important as where we ARE playing)

**3. Who We Sell To — ICPs and Personas**
- The 3 priority personas (from Step 3)
- Each persona summarized as: who they are, what hurts, what they want, how they buy
- The Pain-Qualified Segment thesis — the single shared pain that lets us run one motion across multiple segments

**4. What We Sell — Value Proposition by Persona**
- For each priority persona: the value prop expressed in their language, with the proof points that back it up
- The front-end offers we lead with per persona

**5. How We Source — Account & Contact Strategy**
- The top 3 sources (from Step 4) with why
- The keyword strategy and qualification logic (from Step 5) in plain English
- Expected output volume per quarter

**6. How We Engage — Messaging & Channel Approach**
- The messaging spine (from Step 6) — what every script has in common
- Channel sequencing (email → LinkedIn → call → re-engage)
- The cadence rhythm

**7. The Operating Plan — Next 90 Days**
- Week 1–2 deliverables
- Month 1 milestones
- Quarter 1 targets (volume + conversion expectations + revenue expected)
- The single metric that tells us this thesis is working

**8. Risks & Open Questions**
- Top 3 things that could break the thesis
- Top 3 questions we still need to validate (and how)

**9. Appendix Index**
- Pointer to PDF #1 (customized prompts)
- Pointer to PDF #2 (raw outputs from each step)
- Reference list for any external data cited

### Voice and format

- **C-suite voice.** Clear, confident, no hedging, no filler. If you don't have evidence for a claim, say "Hypothesis to validate" rather than asserting it.
- **Scannable.** Headings, bullets, tables, callouts. Anything important should be visible from a 30-second skim.
- **Evidence-anchored.** Every strategic claim points back to which prior step's output supports it.
- **Markdown output** with proper heading hierarchy (H1 for doc title, H2 for sections, H3 for subsections). The PDF builder will render this with full design treatment.

### One last thing

End the thesis with a single paragraph titled **"The One Bet."** Strip away all the analysis. If we could only make one strategic bet from everything above, what is it? That paragraph is what gets quoted in the all-hands.
