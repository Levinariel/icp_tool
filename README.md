# GTM Strategy Builder

**Build a complete go-to-market strategy for your company in one Claude Code run.**

This is a packaged Claude Code Skill that runs a 7-step research chain on your company and produces three polished PDFs:

1. **Customized Prompts** — every prompt used, with your company's data substituted in
2. **Raw Outputs** — full research output from every step
3. **Executive GTM Thesis** — leadership-ready strategic plan, formatted for the C-suite

You run it on **your own company**. Founders, heads of growth, GTM engineers, sales leaders — anyone who needs a structured strategic foundation for outbound and doesn't want to start from a blank page.

---

## What you'll get back

| File | What it contains | Who reads it |
|---|---|---|
| `01-customized-prompts.pdf` | The 8 prompts used in the chain, post-substitution | You — to understand what was actually run, or to re-run prompts manually |
| `02-raw-outputs.pdf` | Full research output from each of the 7 steps | You and your strategy team — to see the underlying analysis |
| `03-executive-thesis.pdf` | A leadership-ready GTM thesis with TOC, sections, and a "One Bet" closer | Your CEO, board, and leadership team |

---

## Prerequisites

- **Claude Code** installed and working ([install guide](https://docs.claude.com/claude-code))
- **Python 3.10+** with `reportlab`:
  ```
  pip install reportlab
  ```

That's it. No Firecrawl, no API keys, no external services. The skill uses Claude Code's built-in `WebFetch`.

---

## 5-minute setup

```
# 1. Clone or download the repo
git clone https://github.com/Levinariel/icp_tool.git
cd icp_tool

# 2. Copy the inputs template
cp -r inputs-template inputs

# 3. Fill in inputs/company_info.md and inputs/company_url.txt
#    (open them in your editor — the placeholders tell you what goes where)

# 4. Launch Claude Code from this folder
claude

# 5. In Claude Code, type:
/gtm-strategy-builder
```

> **Prefer no git?** Click **Code → Download ZIP** on the GitHub page (or grab the release zip from the Releases tab), unzip it, then start at step 2 above.

The skill auto-loads from `.claude/skills/gtm-strategy-builder/` because you're running Claude Code from the repo root.

---

## What you need to fill in (10 minutes)

Inside `inputs/` (after you copy from `inputs-template/`):

| File | Required? | What goes in |
|---|---|---|
| `company_url.txt` | ✅ Required | Your homepage URL + 3–6 key pages (About, Pricing, Customers, Product) |
| `company_info.md` | ✅ Required | The form about your company — what you sell, who you sell to, GTM motions, ICP hypotheses |
| `company_snapshot.md` | Fallback | Only fill in if WebFetch fails — paste your About/Product/Pricing page text |
| `voice_notes.md` | Optional | Internal call transcripts, strategy memos, board notes — sharpens the executive thesis |
| `sales_assets/` | Optional | Drop existing decks, one-pagers, case studies in here |

Open `inputs/README.md` for the full pre-flight checklist.

---

## How it works

```
    ┌─────────────────────────────────────────────────┐
    │  /gtm-strategy-builder                          │
    └────────────────────┬────────────────────────────┘
                         │
                         ▼
    ┌─────────────────────────────────────────────────┐
    │  Phase 0 — Pre-flight validation                │
    │  Checks inputs/ exists, required fields filled  │
    └────────────────────┬────────────────────────────┘
                         │
                         ▼
    ┌─────────────────────────────────────────────────┐
    │  Phase 1 — Hybrid web fetch (no Firecrawl)      │
    │  WebFetch your URLs → fall back to snapshot.md  │
    └────────────────────┬────────────────────────────┘
                         │
                         ▼
    ┌─────────────────────────────────────────────────┐
    │  Phase 2 — 7 chained research prompts           │
    │  Each step's output feeds the next:             │
    │  0. Snapshot → 1. Market → 2. TAM → 3. ICP →    │
    │  4. Accounts → 5. Contacts → 6. Messaging →     │
    │  7. Executive Thesis                            │
    │  Checkpoints saved to .tmp/ after each step     │
    └────────────────────┬────────────────────────────┘
                         │
                         ▼
    ┌─────────────────────────────────────────────────┐
    │  Phase 3 — PDF generation (reportlab)           │
    │  Three PDFs into {Your-Company}-GTM-Strategy/   │
    └─────────────────────────────────────────────────┘
```

---

## Failure-resistance built in

- **Pre-flight validation** — refuses to start until inputs are complete. No half-baked PDFs.
- **Checkpointing** — every step saves to `.tmp/` so a crash doesn't lose 30 minutes of work. Re-run picks up where it left off.
- **Hybrid web fetch** — tries `WebFetch` first; gracefully falls back to a paste-text template when sites block it.
- **Snapshot injection** — Step 0 builds a one-page company snapshot that's prepended to every subsequent prompt, so context never drifts.
- **Per-run output folder** — multiple runs don't collide.

---

## Troubleshooting

**"WebFetch couldn't pull these URLs"**
→ Open `inputs/company_snapshot.md`, paste the About / Product / Pricing / Customers section text from your website, re-run.

**"reportlab is not installed"**
→ Run `pip install reportlab` in the same Python environment Claude Code uses.

**"company_info.md still has placeholders"**
→ Open `inputs/company_info.md` and replace every `<...>` with real content. The skill is strict about this on purpose — placeholder data ruins the output.

**"I want to re-run a single step without redoing the whole chain"**
→ Delete only the relevant `.tmp/step-N-*.md` files and re-run. The skill detects the gap and resumes from there.

**"The PDFs look wrong / formatting is off"**
→ Check that the markdown in `.tmp/step-N-output.md` is well-formed. The PDF builder handles standard markdown (headings, lists, tables, code blocks) — exotic formatting may not render perfectly.

---

## License

See `LICENSE.md`. This package is licensed for personal and internal-company use. Resale, repackaging, or commercial redistribution requires written permission.

---

## Credits

Lead magnet by **Ariel Levin** ([SDRLabs](https://sdrlabs.io)).
