# Step 3 — ICP Mapping and Validation

**Purpose:** Build precision Ideal Customer Profiles for each priority segment, with multi-layer pain modeling and persona-segment ranking.

**Inputs the skill substitutes in:**
- `{{SNAPSHOT}}` — Step 0 output
- `{{COMPANY_NAME}}`
- `{{STEP_2_OUTPUT}}` — TAM mapping output
- `{{COMPANY_INFO}}` — full contents of `inputs/company_info.md`

**Output target:** `.tmp/step-3-output.md`

---

## PROMPT (substitute variables, then send to Claude)

{{SNAPSHOT}}

---

The TAM map and the company info form give you everything you need to design real ICPs for {{COMPANY_NAME}}. Stop at "VP of Sales at a 200-person SaaS" — that's not an ICP, that's a Crunchbase filter. Real ICPs name the human who feels the pain, what hurts, and why they'd actually take a meeting.

### Part A — Persona development per priority segment

For each of the priority segments from Step 2, build 2–3 personas. Each persona needs:

**Demographics**
- Job titles (primary + 3–5 common variations)
- Department they sit in
- Seniority level and span of control
- Tenure norms in the role

**Psychographics**
- Top 3 KPIs they're measured on
- Daily and weekly workflow rhythm
- Communication preferences (channel, tone, length)
- Where they actually consume content (LinkedIn / Slack communities / podcasts / newsletters / events)
- Influence map — who they trust, who they ask before saying yes

**Four layers of pain**
1. **Operational** — the daily friction that makes their week worse
2. **Strategic** — the bigger initiative or org-level outcome that's at risk
3. **Personal** — what hurts THEM (career risk, reputation, workload, late nights)
4. **Financial** — the dollar consequence of the pain, ideally quantified

**Buying behavior**
- How they research a solution (Google / peer ask / analyst / community)
- Budget authority — sole signer, recommender, or influencer
- Procurement and security review reality
- Vendor preferences (incumbent loyalty, must-have integrations, deal-breakers)

### Part B — Pain-Qualified Segments

Group personas across segments into **Pain-Qualified Segments** — clusters of personas who share a primary pain even if they sit in different industries. For each cluster:
- The shared pain in one sentence
- Quantified business impact (range)
- Why this cluster is reachable as one motion (or why it isn't)

### Part C — Prioritization matrix

Rank every persona-segment combination on:
1. Pain severity (1–10)
2. Solution fit (1–10)
3. Accessibility — how reachable they are via outbound / inbound (1–10)
4. Prospect volume — how many qualified contacts exist (1–10)

Total score, sort descending. Top 5 get a one-line "go-to-market thesis" each.

### Output format
Markdown. Personas as structured cards. Pain-Qualified Segments as a table. Prioritization matrix as a sortable table. End with **"The 3 personas to build messaging for first"**.
