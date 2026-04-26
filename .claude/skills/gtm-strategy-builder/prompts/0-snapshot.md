# Step 0 — Company Snapshot

**Purpose:** Build a one-page strategic snapshot of YOUR company that gets prepended to every subsequent prompt. This anchors context across all 7 steps so nothing drifts.

**Inputs the skill substitutes in:**
- `{{COMPANY_NAME}}` — pulled from `inputs/company_info.md`
- `{{FETCHED_PAGES}}` — concatenated WebFetch output from `inputs/company_url.txt`, plus `inputs/company_snapshot.md` if WebFetch was thin
- `{{COMPANY_INFO}}` — full contents of `inputs/company_info.md`
- `{{VOICE_NOTES}}` — full contents of `inputs/voice_notes.md` (may be empty)
- `{{SALES_ASSETS_SUMMARY}}` — short list of filenames in `inputs/sales_assets/`

**Output target:** `.tmp/step-0-output.md`

---

## PROMPT (substitute variables, then send to Claude)

You are sitting in the GTM seat at {{COMPANY_NAME}} and your job today is to compress everything we know about the business into a single working brief — the kind of one-pager a head of growth pins to the wall and references every time a strategy question comes up.

Read everything below and then synthesize a clean, dense, **one-page company snapshot** in markdown. No fluff, no marketing language, no hedging. Just the facts a GTM operator needs at their fingertips.

The snapshot must cover, in this order:

1. **Identity** — legal name, what the company sells in one plain sentence, founding year if stated, headquarters location.
2. **Product / Offering** — the core product or service, plus any adjacent products or modules. Pricing model and rough price points if available.
3. **Customers today** — named accounts or customer types, segment shape (SMB / mid-market / enterprise), industries currently served, geographic footprint.
4. **Revenue model** — how money is actually made (subscription, usage, pro-services, marketplace, etc.), contract length norms, any recurring vs one-time mix.
5. **Tech stack** — what's known or inferable about how the product is built and what it integrates with.
6. **Team & Stage** — headcount range, funding stage if known, notable leadership.
7. **Current GTM motions** — outbound, inbound, partnerships, PLG, events. What's actually working vs aspirational.
8. **Stated value proposition** — pulled from the company's own marketing copy, in their own framing.
9. **Strategic context** — anything from voice notes, internal memos, or sales assets that reveals where leadership thinks the next 12 months should go.

Format as markdown with clear headings. Cap the whole thing at one page (≈500 words). If a field is unknown, write "Unknown — needs founder input" rather than guessing.

### Source material

**Web pages and pasted snapshot:**
{{FETCHED_PAGES}}

**Company info form (filled in by the operator):**
{{COMPANY_INFO}}

**Voice notes / internal context:**
{{VOICE_NOTES}}

**Sales assets available in inputs/sales_assets/:**
{{SALES_ASSETS_SUMMARY}}
