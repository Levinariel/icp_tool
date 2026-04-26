# Step 1 — Deep Market Research

**Purpose:** Produce a structured intelligence brief on the market YOUR company plays in. Output feeds Steps 2–7.

**Inputs the skill substitutes in:**
- `{{SNAPSHOT}}` — Step 0 output (always prepended)
- `{{COMPANY_NAME}}`
- `{{WEB_RESEARCH}}` — live search results from Phase 1.5 (competitor pages, market data, industry reports)

**Output target:** `.tmp/step-1-output.md`

---

## PROMPT (substitute variables, then send to Claude)

{{SNAPSHOT}}

---

**Live web research (competitor pages, market sizing, industry reports — fetched before this step):**
{{WEB_RESEARCH}}

---

You're the GTM operator at {{COMPANY_NAME}} and you're about to brief leadership on the market reality. Build a structured intelligence dossier — not a marketing one-pager, a working document with numbers in it.

The dossier has five sections. Each section needs quantifiable metrics where they exist and a clear "what this means for our GTM" callout at the end of each section.

### 1. Company analysis (your own company, sharpened)
Push past the snapshot and surface the operating mechanics:
- What we actually sell (offerings, modules, packaging tiers)
- How we make money (pricing model, average contract value if known, expansion motion)
- What we run on (tech stack, integrations, infra dependencies)
- Where we operate (geographic presence, regulatory exposure)

### 2. Market landscape
- Total Addressable Market estimate with the math behind it (bottom-up if possible, top-down as backup)
- Serviceable Addressable Market and Serviceable Obtainable Market — show the funnel
- Buyer journey stages, from problem-awareness through renewal
- Seasonal and budget-cycle patterns that affect close timing
- Regulatory environment and any upcoming changes that move the market

### 3. Value proposition analysis
- ROI metrics our buyers care about, with rough magnitudes (% lift, $ saved, hours back)
- Where our pricing power comes from (switching costs, network effects, IP, brand)
- Differentiators that survive a competitive bake-off vs ones that don't

### 4. Competitive intelligence
- Direct competitors — name them, segment them by who they really compete with
- Indirect competitors and substitute solutions (including "do nothing" and "build in-house")
- Win/loss factors — why deals are won, why deals are lost
- White space — segments or use cases where no incumbent has clear ownership

### 5. GTM challenges
- Sales cycle friction points (procurement, security review, multi-stakeholder buy-in)
- Buyer education burden — what does the buyer need to learn before they can say yes
- Channel dynamics, partner conflicts, and any disintermediation risk

### Output format
Return a markdown report with the five sections above, numbered subsections, tables where comparison helps, and a final **"Top 5 strategic implications"** list at the end. Be specific. If a number is an estimate, label it as such and show your reasoning.
