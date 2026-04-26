# Step 5 — Contact Sourcing, Enrichment, and Qualification

**Purpose:** Generate the targeting keyword library and contact-level qualification framework so the operator can pull contacts out of qualified accounts and score them against the ICPs.

**Inputs the skill substitutes in:**
- `{{SNAPSHOT}}` — Step 0 output
- `{{COMPANY_NAME}}`
- `{{STEP_3_OUTPUT}}` — ICP output
- `{{STEP_4_OUTPUT}}` — Account sourcing output

**Output target:** `.tmp/step-5-output.md`

---

## PROMPT (substitute variables, then send to Claude)

{{SNAPSHOT}}

---

You're the Prospect Intelligence Keyword Architect at {{COMPANY_NAME}}. The ICPs are defined and the qualified account list is ready. Now we need the keyword library that powers Apollo and Clay searches, plus the contact-level qualification rules that filter for the right human inside each account.

### Part A — Keyword library (six categories)

Build the library across six categories. For each category, generate the volume specified, then collapse into broad / precision / ultra-targeted strings at the end.

1. **Job title variations — 15 to 20.**
   Include current titles, near-synonyms, regional spellings, French/German/Spanish equivalents if our TAM is international, and 2–3 forward-looking titles (e.g., "RevOps Lead" before it became standard).

2. **Industry terms — 10 to 15.**
   Industry labels as buyers describe themselves in their LinkedIn bios, NOT how analysts describe them. Include sub-vertical phrasing.

3. **Solution keywords — 10 to 15.**
   Words that show up when our buyer is actively searching for a solution like ours. Include category names, common abbreviations, and competitor product names where appropriate.

4. **Pain point indicators — 8 to 12.**
   Phrases buyers themselves use to describe the problem. Pull these from voice notes, sales calls, and review sites — not marketing copy.

5. **Company descriptors — 5 to 10.**
   Firmographic phrases that show up in company About pages and indicate fit (e.g., "Series B SaaS", "PLG-led", "developer-first", "regulated industry").

6. **Intent signals — 5 to 8.**
   Trigger phrases that suggest the company is in-market: hiring keywords, recent funding, leadership changes, product launches, RFP signals.

### Part B — Three keyword string variations

Compose the keywords above into ready-to-paste search strings:
1. **Broad string** — maximizes volume, accepts noise
2. **Precision string** — narrower, higher signal
3. **Ultra-targeted string** — highest specificity, smallest list

Format each as Apollo/LinkedIn boolean syntax, then provide a Clay-compatible variant.

### Part C — Contact enrichment plan

For each contact pulled, what do we enrich:
- Verified work email (with provider — Hunter, Apollo, Anymail, etc.)
- Direct phone where available
- LinkedIn URL
- Tenure in role
- Past roles for personalization hooks
- Activity signals (recent posts, comments, role changes)

### Part D — Contact-level qualification

Define the rules that determine whether a sourced contact passes through to outreach:
- Title match strictness (exact / fuzzy / by-seniority-and-department)
- Department validation
- Seniority floor
- Tenure threshold (avoid people in role <30 days unless they're the buyer)
- Activity signals that boost or kill a contact

Output as pseudocode an operator can drop into Clay.

### Output format
Markdown. Keyword library as 6 numbered tables. Three boolean strings in code blocks. Enrichment plan as a table. Qualification logic as a code block. End with **"Recommended sequence: pull 100 contacts from the precision string first, validate, then scale."**
