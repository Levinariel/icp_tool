# Step 2 — TAM Mapping

**Purpose:** Take the market research and turn it into a ranked, sized map of every industry segment YOUR company could realistically serve.

**Inputs the skill substitutes in:**
- `{{SNAPSHOT}}` — Step 0 output
- `{{COMPANY_NAME}}`
- `{{STEP_1_OUTPUT}}` — full Step 1 market research
- `{{WEB_RESEARCH}}` — live search results from Phase 1.5 (market sizing, segment data, analyst reports)

**Output target:** `.tmp/step-2-output.md`

---

## PROMPT (substitute variables, then send to Claude)

{{SNAPSHOT}}

---

**Live web research (market sizing, segment data, analyst reports — fetched before this step):**
{{WEB_RESEARCH}}

---

You have the Step 1 market research below. Your job now is to convert that landscape into a concrete TAM map for {{COMPANY_NAME}} — every industry and sub-industry segment that could realistically buy from us, sized and ranked.

### Part A — Segment inventory

For every qualifying industry and sub-industry segment, build a row with:
- NAICS code (4-digit and 6-digit where the sub-industry is meaningful)
- Estimated number of qualifying companies in the segment
- Adoption readiness for our category (early / growing / mature / saturated)
- Typical budget authority — where the buying power sits and how much it controls
- Decision timeline (weeks → quarters → annual cycles)
- Top 1–3 business challenges this segment faces that we address
- What they're using today (incumbents and home-grown solutions)
- Buying triggers — the events that put us on their radar
- Compliance or regulatory requirements that affect the sale

### Part B — Scoring and ranking

Score every segment on a weighted matrix across these five dimensions, 1–10 each:
1. **Market size** — number of qualifying accounts × average potential deal value
2. **Solution fit** — how directly our product solves their primary pain
3. **Sales cycle efficiency** — how fast deals close, how few stakeholders are needed
4. **Deal value** — average ACV potential
5. **Education required** — inverse score (less education needed = higher)

Apply weights you can justify (e.g., 30/25/15/20/10) and produce a ranked table.

### Part C — Top 10 deep dive

For the top 10 segments by total weighted score, expand each into a full opportunity profile:
- Qualified company count (with sourcing notes — where would we actually find these accounts)
- Average deal size assumption with reasoning
- Realistic 24-month revenue projection at 1%, 3%, and 5% segment penetration
- Recommended GTM motion for that segment (PLG, outbound, channel, events, etc.)
- Why this segment ranked where it did — the one-paragraph thesis

### Output format
Markdown report with three parts as above. Use tables for Parts A and B. Part C is one segment per heading. End with a **"Recommended top 3 segments to attack first"** section explaining the prioritization logic.
