# Step 4 — Account Sourcing, Enrichment, and Qualification

**Purpose:** Identify where to find qualified accounts, enrich them, and qualify them against ICPs. Output is a sourcing playbook — not a finished list (the operator runs the actual extraction).

**Inputs the skill substitutes in:**
- `{{SNAPSHOT}}` — Step 0 output
- `{{COMPANY_NAME}}`
- `{{STEP_3_OUTPUT}}` — ICP output
- `{{TARGET_INDUSTRY}}` — derived from top-ranked segment in Step 2
- `{{TARGET_REGION}}` — pulled from `inputs/company_info.md` if present, else "Global"

**Output target:** `.tmp/step-4-output.md`

---

## PROMPT (substitute variables, then send to Claude)

{{SNAPSHOT}}

---

You're the Lead Intelligence Analyst at {{COMPANY_NAME}}. The ICPs are locked. Now we need a sourcing playbook that tells our team exactly where to find these accounts, what to enrich them with, and how to qualify them before anyone wastes a sales cycle.

Target industry focus: **{{TARGET_INDUSTRY}}**
Target region: **{{TARGET_REGION}}**

### Part A — Source inventory (15+ sources, three tiers)

Identify at least 15 distinct data sources. Sort them into three tiers:

**Primary tier — paid premium databases**
Examples (find what fits our segment): Apollo, ZoomInfo, Cognism, Lusha, Clay, LinkedIn Sales Navigator, Crunchbase Pro, PitchBook, Owler.

**Secondary tier — industry directories and association lists**
Trade association rosters, conference attendee lists, government registries, vertical-specific directories, awards lists, accelerator portfolios, funding announcements.

**Experimental tier — scrapable / unconventional**
Job boards (proxy for tech stack and growth), G2/Capterra reviewers (active buyers), GitHub repos (technical buyers), podcast guest lists, newsletter sponsorships, Reddit/Slack community member rolls.

For every source, score on a 1–10 scale:
- Relevance to our ICP
- Data quality (freshness, accuracy)
- Volume available
- Cost efficiency (cost per usable record)
- Update frequency
- Compliance posture (GDPR, CCPA, CAN-SPAM, opt-in vs opt-out)

### Part B — Account enrichment plan

For accounts pulled from the sources above, define what we layer on top:
- Firmographic data (employee count, revenue, growth rate, location, industry codes)
- Technographic data (tech stack, integrations in use, recent migrations)
- Intent data (research signals, hiring patterns, funding events, leadership changes, product launches)
- Buying signals specific to our category

For each enrichment layer, name the recommended tool/source and the cost order-of-magnitude.

### Part C — ICP qualification logic

Define the rules that move an account from "raw" → "qualified":
- Hard filters (must-have firmographic / technographic conditions)
- Soft scoring (signals that bump a score up or down)
- Disqualifiers (anything that auto-removes an account)

Output the logic as pseudocode the operator can drop into Clay or a spreadsheet.

### Part D — Execution roadmap

A step-by-step plan the operator can run this week:
1. Which 3 sources to hit first and why
2. The extraction → enrichment → qualification pipeline
3. Quality control checkpoints (manual sample reviews, dedup logic)
4. Expected output volume (raw → enriched → qualified)
5. Realistic timeline and effort estimate

### Output format
Markdown. Source inventory as a sortable table. Enrichment plan as a table. Qualification logic as a code block. Roadmap as a numbered list with concrete actions, not platitudes.
