# Inputs — Fill These In Before Running

This folder is the **only** thing you need to prepare before running `/gtm-strategy-builder`. Everything else is automated.

> **First step:** Copy this folder to `inputs/` (the skill reads from `inputs/`, not from `inputs-template/`):
> ```
> cp -r inputs-template inputs
> ```
> Then fill in the files inside `inputs/` — leave this template untouched so future runs always have a clean baseline.

---

## What goes where

### 1. `company_url.txt` — required
One URL per line. Start with your homepage. Add 3–6 high-value pages (About, Pricing, Product, Customers, Case Studies). The skill will WebFetch these automatically.

```
https://yourcompany.com
https://yourcompany.com/about
https://yourcompany.com/pricing
https://yourcompany.com/customers
```

### 2. `company_info.md` — required
The form about your company. Replace every `<...>` placeholder with real content. Don't leave any required field blank — the skill will refuse to start until they're filled in.

This is the equivalent of an "onboarding form" you'd give to a strategy consultant — except it's about **your own company**, not a client.

### 3. `company_snapshot.md` — fallback
Leave it as-is **unless** WebFetch fails on your URLs (some sites block it, JS-heavy sites return blank). If the skill stops and asks you to fill this in, paste the actual text content of your About / Product / Pricing / Customers pages here.

### 4. `voice_notes.md` — optional but powerful
The single biggest accelerant. Paste any of:
- Internal call transcripts (Loom, Otter, Fireflies)
- Strategy memos
- Board deck notes
- Founder/CEO interviews
- Sales call recordings of your best closers

The more leadership-level context you paste here, the sharper the executive thesis becomes. Leave empty if you don't have these — the skill will still work.

### 5. `sales_assets/` — optional
Drop any existing PDFs, decks, one-pagers, case studies, or sales collateral into this folder. The skill will read filenames and reference them where useful. (Full PDF parsing isn't done by this skill — these are signal flags for what already exists.)

---

## What you'll get back

After ~10–20 minutes of runtime, three PDFs land in a new folder named `{Your-Company}-GTM-Strategy/`:

1. `01-customized-prompts.pdf` — every prompt that was used, with your data substituted in
2. `02-raw-outputs.pdf` — full research outputs from all 7 steps
3. `03-executive-thesis.pdf` — leadership-ready GTM thesis

---

## Pre-flight checklist

Before you type `/gtm-strategy-builder`, confirm:

- [ ] `inputs/` exists (you copied `inputs-template/` to `inputs/`)
- [ ] `inputs/company_url.txt` has at least your homepage URL
- [ ] `inputs/company_info.md` has every required field filled in (no `<...>` placeholders left)
- [ ] You have `reportlab` installed: `pip install reportlab`
- [ ] You're running this from inside the `gtm-strategy-builder/` folder (so the skill auto-loads)
