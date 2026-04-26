---
name: gtm-strategy-builder
description: Build a complete go-to-market strategy for YOUR company in one run. Pre-flight validates inputs, runs 7 chained research prompts (market → TAM → ICP → accounts → contacts → messaging → executive thesis) using your company's data, and produces 3 polished PDFs (customized prompts, raw outputs, and a leadership-ready GTM thesis). Use when the user types `/gtm-strategy-builder`, asks to "build a GTM strategy for my company", or wants the executive thesis deliverable.
allowed-tools: Read, Write, Edit, Bash, WebFetch, Glob, Grep
---

# GTM Strategy Builder — Orchestration Directive

You are the orchestrator for a 7-step go-to-market research pipeline. The user runs this on **their own company** (they're an in-house operator — founder, head of growth, GTM engineer, or sales lead — not an agency).

Your job: validate inputs, run the chain end-to-end, produce 3 PDF deliverables. Be deterministic. Don't skip steps. Don't editorialize the prompts — they're licensed copy. Pass them through verbatim with variable substitution.

---

## Phase 0 — Pre-flight validation

Before doing anything else:

1. **Verify `inputs/` exists.** If it doesn't, instruct the user to run:
   ```
   cp -r inputs-template inputs
   ```
   Then stop.

2. **Verify required input files have content** (not just exist — actual content > 50 chars):
   - `inputs/company_url.txt` — at least one URL
   - `inputs/company_info.md` — fields filled in (search for "TODO" or empty headings)
   - `inputs/company_snapshot.md` — may be empty if WebFetch will succeed (handled in Phase 1)
   - `inputs/voice_notes.md` — may be empty (optional)
   - `inputs/sales_assets/` — may be empty

3. If any required field is missing, **stop cleanly** and tell the user EXACTLY what to fix. List file paths and what to add. Do not proceed.

4. **Extract `COMPANY_NAME`** from `inputs/company_info.md`. Use it to define `OUTPUT_DIR = {COMPANY_NAME}-GTM-Strategy/` (slugify spaces and special chars).

5. **Check for existing checkpoints in `.tmp/`.** If `.tmp/step-N-output.md` files exist, ask the user: "Resume from Step N+1 (existing checkpoints found) or start fresh (deletes `.tmp/`)?" Wait for answer.

---

## Phase 1 — Hybrid web fetch (no Firecrawl)

For each URL in `inputs/company_url.txt`:

1. Run `WebFetch(url)` with prompt: "Extract the full text content of this page. Include headings, body copy, pricing, customer logos, and any product details. Skip navigation and footer."
2. Save result to `.tmp/fetched-{n}.md` with the source URL as the first line.
3. If the fetch errors OR the result is < 500 chars OR the result is dominated by "JavaScript required" / "Enable cookies" boilerplate, mark this URL as **failed**.

After all company URL fetches:

- If any URLs failed AND `inputs/company_snapshot.md` is empty (or only contains the template placeholders), **STOP cleanly**:
  ```
  WebFetch couldn't pull these URLs:
    - {failed_url_1}
    - {failed_url_2}

  Open inputs/company_snapshot.md and paste the About, Product, Pricing,
  and Customers sections from your company's website. Then re-run
  /gtm-strategy-builder.
  ```
- If all fetches succeeded OR snapshot has content, concatenate everything into `.tmp/fetched-pages.md` (fetched content + snapshot content).

**Then fetch competitor and market research URLs:**

1. Check if `inputs/competitor_urls.txt` exists and has non-comment lines. If empty or missing, skip this step and set `{{WEB_RESEARCH}}` to an empty string.
2. For each non-comment URL in `inputs/competitor_urls.txt`, run `WebFetch(url)` with prompt: "Extract the full text content of this page. Include product descriptions, pricing, customer segments, key features, and any market or industry data. Skip navigation and footer."
3. Save all results concatenated to `.tmp/web-research.md`, with each block prefixed by its source URL.
4. Failed fetches: log the URL as failed but continue — do not stop the run.
5. Set `{{WEB_RESEARCH}}` = contents of `.tmp/web-research.md` (or empty string if file was not created).

---

## Phase 2 — Sequential prompt execution

For each step 0 through 7:

1. **Read the prompt file** at `.claude/skills/gtm-strategy-builder/prompts/{N}-{name}.md`.
2. Extract the section under `## PROMPT` (the actual prompt text after variable substitution).
3. **Substitute variables.** The variables for each step are listed at the top of each prompt file. Source them from:
   - `{{COMPANY_NAME}}` — from `inputs/company_info.md`
   - `{{FETCHED_PAGES}}` — `.tmp/fetched-pages.md`
   - `{{COMPANY_INFO}}` — `inputs/company_info.md` raw
   - `{{VOICE_NOTES}}` — `inputs/voice_notes.md` raw
   - `{{SALES_ASSETS_SUMMARY}}` — `ls inputs/sales_assets/` output as a list
   - `{{SNAPSHOT}}` — `.tmp/step-0-output.md`
   - `{{STEP_N_OUTPUT}}` — `.tmp/step-N-output.md`
   - `{{TARGET_INDUSTRY}}` — extract the top-ranked segment label from Step 2's output
   - `{{TARGET_REGION}}` — pull from `inputs/company_info.md` "Geographic focus" field; default to "Global"
   - `{{TOP_PERSONAS}}` — extract the "3 personas to build messaging for first" section from Step 3's output
   - `{{WEB_RESEARCH}}` — contents of `.tmp/web-research.md` (from Phase 1.5); empty string if file does not exist

4. **Save the substituted prompt** to `.tmp/step-{N}-prompt.md`. This is what feeds PDF #1.

5. **Execute the prompt** — send the substituted prompt as a fresh prompt to yourself (the model). Be thorough; this is the core research work. Take your time. Use the full context to do good research.

6. **Save the output** to `.tmp/step-{N}-output.md`. This is what feeds PDF #2.

7. Tell the user "Step {N} complete — {short label}. Moving on to step {N+1}." Then proceed.

**Order of execution:** Step 0 (snapshot) → Step 1 → Step 2 → Step 3 → Step 4 → Step 5 → Step 6 → Step 7.

---

## Phase 3 — PDF generation

After Step 7 completes:

1. Ensure `reportlab` is installed: `python3 -c "import reportlab"` — if it errors, tell the user `pip install reportlab` and stop.
2. Create the output directory: `mkdir -p "{OUTPUT_DIR}"`.
3. Run the PDF builder:
   ```
   python3 .claude/skills/gtm-strategy-builder/scripts/build_pdfs.py \
     --company "{COMPANY_NAME}" \
     --tmp-dir .tmp \
     --output-dir "{OUTPUT_DIR}"
   ```
4. The script produces:
   - `{OUTPUT_DIR}/01-customized-prompts.pdf` — the 8 prompts after variable substitution
   - `{OUTPUT_DIR}/02-raw-outputs.pdf` — all 8 raw markdown outputs concatenated with section dividers
   - `{OUTPUT_DIR}/03-executive-thesis.pdf` — Step 7's output rendered with full design treatment (TOC, headers, page numbers, section dividers)

5. List the 3 PDF paths to the user. Tell them where to find them.

---

## Phase 4 — Final report to user

Output a closing summary:

```
✅ GTM Strategy build complete for {COMPANY_NAME}.

Three PDFs are ready in ./{OUTPUT_DIR}/:
  1. 01-customized-prompts.pdf  — every prompt that was used, customized for your company
  2. 02-raw-outputs.pdf         — full research outputs from all 7 steps
  3. 03-executive-thesis.pdf    — leadership-ready GTM thesis

Suggested next step: open 03-executive-thesis.pdf, read "The One Bet"
section at the end, then walk leadership through the document.

Checkpoint files are preserved in .tmp/ — delete them when you're ready
to start a fresh run for a different company or a refreshed analysis.
```

---

## Error handling rules

- **Never produce partial outputs.** If any step fails, save what you have to `.tmp/`, tell the user exactly what failed and where, and stop.
- **Never skip the pre-flight.** It exists to prevent garbage-in-garbage-out runs.
- **Never modify the prompt files.** They're licensed copy. Variable substitution only.
- **Always preserve `.tmp/` checkpoints** so the user can resume.
- **Never invent missing data.** If `company_info.md` doesn't have a field, write "Unknown" in the output rather than fabricating.

---

## What this skill does NOT do

- It does not pull contacts or accounts from external databases. It produces the **playbook** for sourcing — the operator runs the actual extraction in Apollo/Clay/etc.
- It does not send emails. It produces the **scripts** — the operator wires them into their sequencer.
- It does not validate ICPs against live data. It produces ICP **hypotheses** — Step 7 explicitly calls out which hypotheses still need validation.
