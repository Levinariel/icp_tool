#!/usr/bin/env python3
"""
GTM Strategy Builder — PDF generator.

Reads checkpoint files from `.tmp/` produced by the SKILL.md orchestration and
emits three PDFs into the per-company output directory:

  01-customized-prompts.pdf   — every step prompt after variable substitution
  02-raw-outputs.pdf          — every step raw output, concatenated
  03-executive-thesis.pdf     — Step 7 only, with full leadership-document treatment

Usage:
  python3 build_pdfs.py --company "Acme Corp" --tmp-dir .tmp --output-dir "Acme-Corp-GTM-Strategy"

Requires: reportlab  (pip install reportlab)
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from dataclasses import dataclass
from pathlib import Path

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    from reportlab.lib.pagesizes import LETTER
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import inch
    from reportlab.platypus import (
        BaseDocTemplate,
        Frame,
        PageBreak,
        PageTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle,
    )
except ImportError:
    sys.stderr.write(
        "ERROR: reportlab is not installed.\n"
        "Install it with:  pip install reportlab\n"
    )
    sys.exit(1)


# ---------------------------------------------------------------------------
# Step metadata
# ---------------------------------------------------------------------------

STEPS = [
    (0, "Company Snapshot"),
    (1, "Deep Market Research"),
    (2, "TAM Mapping"),
    (3, "ICP Mapping and Validation"),
    (4, "Account Sourcing, Enrichment, and Qualification"),
    (5, "Contact Sourcing, Enrichment, and Qualification"),
    (6, "Messaging Creation"),
    (7, "Executive GTM Thesis"),
]


@dataclass
class StyleKit:
    body: ParagraphStyle
    h1: ParagraphStyle
    h2: ParagraphStyle
    h3: ParagraphStyle
    code: ParagraphStyle
    cover_title: ParagraphStyle
    cover_subtitle: ParagraphStyle
    cover_meta: ParagraphStyle
    toc_entry: ParagraphStyle


def make_styles() -> StyleKit:
    base = getSampleStyleSheet()
    return StyleKit(
        body=ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15,
            spaceAfter=8,
            alignment=TA_LEFT,
        ),
        h1=ParagraphStyle(
            "H1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=26,
            spaceBefore=12,
            spaceAfter=14,
            textColor=colors.HexColor("#0B1F3A"),
        ),
        h2=ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=20,
            spaceBefore=14,
            spaceAfter=8,
            textColor=colors.HexColor("#1F4E79"),
        ),
        h3=ParagraphStyle(
            "H3",
            parent=base["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=16,
            spaceBefore=8,
            spaceAfter=4,
            textColor=colors.HexColor("#2E2E2E"),
        ),
        code=ParagraphStyle(
            "Code",
            parent=base["BodyText"],
            fontName="Courier",
            fontSize=9,
            leading=12,
            leftIndent=12,
            backColor=colors.HexColor("#F4F4F4"),
            borderPadding=6,
            spaceAfter=8,
        ),
        cover_title=ParagraphStyle(
            "CoverTitle",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=32,
            leading=40,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#0B1F3A"),
            spaceAfter=12,
        ),
        cover_subtitle=ParagraphStyle(
            "CoverSubtitle",
            parent=base["Title"],
            fontName="Helvetica",
            fontSize=18,
            leading=24,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#1F4E79"),
            spaceAfter=24,
        ),
        cover_meta=ParagraphStyle(
            "CoverMeta",
            parent=base["BodyText"],
            fontName="Helvetica-Oblique",
            fontSize=11,
            leading=16,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#555555"),
        ),
        toc_entry=ParagraphStyle(
            "TOC",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=11,
            leading=18,
        ),
    )


# ---------------------------------------------------------------------------
# Markdown → flowables (intentionally minimal, not a full parser)
# ---------------------------------------------------------------------------

INLINE_BOLD = re.compile(r"\*\*(.+?)\*\*")
INLINE_ITAL = re.compile(r"(?<![*_])\*(?!\*)(.+?)\*(?!\*)")
INLINE_CODE = re.compile(r"`([^`]+)`")


def _escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def _inline(text: str) -> str:
    text = _escape(text)
    text = INLINE_BOLD.sub(r"<b>\1</b>", text)
    text = INLINE_ITAL.sub(r"<i>\1</i>", text)
    text = INLINE_CODE.sub(r'<font face="Courier">\1</font>', text)
    return text


def _split_table_row(row: str) -> list[str]:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    return cells


def md_to_flowables(md: str, styles: StyleKit) -> list:
    """Convert a markdown string to a list of reportlab flowables.

    Supports: H1/H2/H3 headings, paragraphs, bullet/numbered lists, fenced code
    blocks, simple pipe tables, blank-line separators. Nested formatting kept
    minimal — this is a deliverable renderer, not a Jekyll replacement.
    """
    flow: list = []
    lines = md.splitlines()
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Fenced code block
        if stripped.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            code_text = "<br/>".join(_escape(l) for l in buf) or "&nbsp;"
            flow.append(Paragraph(code_text, styles.code))
            continue

        # Headings
        if stripped.startswith("### "):
            flow.append(Paragraph(_inline(stripped[4:]), styles.h3))
            i += 1
            continue
        if stripped.startswith("## "):
            flow.append(Paragraph(_inline(stripped[3:]), styles.h2))
            i += 1
            continue
        if stripped.startswith("# "):
            flow.append(Paragraph(_inline(stripped[2:]), styles.h1))
            i += 1
            continue

        # Pipe table — header line followed by separator then rows
        if (
            "|" in stripped
            and i + 1 < n
            and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1])
        ):
            header = _split_table_row(stripped)
            i += 2  # skip separator
            rows = [header]
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(_split_table_row(lines[i]))
                i += 1
            data = [[Paragraph(_inline(c), styles.body) for c in r] for r in rows]
            tbl = Table(data, repeatRows=1, hAlign="LEFT")
            tbl.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
                        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCCC")),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 6),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                        ("TOPPADDING", (0, 0), (-1, -1), 4),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                        (
                            "ROWBACKGROUNDS",
                            (0, 1),
                            (-1, -1),
                            [colors.white, colors.HexColor("#F7F9FC")],
                        ),
                    ]
                )
            )
            flow.append(tbl)
            flow.append(Spacer(1, 8))
            continue

        # Bullet list
        if re.match(r"^\s*[-*]\s+", line):
            items = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                content = re.sub(r"^\s*[-*]\s+", "", lines[i])
                items.append(content)
                i += 1
            for item in items:
                flow.append(
                    Paragraph(
                        f"&bull;&nbsp;&nbsp;{_inline(item)}",
                        ParagraphStyle(
                            "Bullet",
                            parent=styles.body,
                            leftIndent=14,
                            bulletIndent=0,
                            spaceAfter=2,
                        ),
                    )
                )
            flow.append(Spacer(1, 4))
            continue

        # Numbered list
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(lines[i].strip())
                i += 1
            for item in items:
                flow.append(
                    Paragraph(
                        _inline(item),
                        ParagraphStyle(
                            "Numbered",
                            parent=styles.body,
                            leftIndent=18,
                            spaceAfter=2,
                        ),
                    )
                )
            flow.append(Spacer(1, 4))
            continue

        # Blank line
        if not stripped:
            flow.append(Spacer(1, 6))
            i += 1
            continue

        # Regular paragraph (gather consecutive non-blank lines)
        para_lines = [stripped]
        i += 1
        while i < n and lines[i].strip() and not _looks_like_block(lines[i]):
            para_lines.append(lines[i].strip())
            i += 1
        flow.append(Paragraph(_inline(" ".join(para_lines)), styles.body))

    return flow


def _looks_like_block(line: str) -> bool:
    s = line.strip()
    return (
        s.startswith("#")
        or s.startswith("```")
        or s.startswith("- ")
        or s.startswith("* ")
        or bool(re.match(r"^\d+\.\s+", s))
        or "|" in s
    )


# ---------------------------------------------------------------------------
# Page templates (header / footer / page numbers)
# ---------------------------------------------------------------------------


def _draw_chrome(canvas, doc, header_text: str, company: str) -> None:
    canvas.saveState()
    width, height = LETTER

    # Header band
    canvas.setFillColor(colors.HexColor("#0B1F3A"))
    canvas.rect(0, height - 0.6 * inch, width, 0.6 * inch, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(0.6 * inch, height - 0.38 * inch, header_text)
    canvas.setFont("Helvetica", 9)
    canvas.drawRightString(width - 0.6 * inch, height - 0.38 * inch, company)

    # Footer rule + page number
    canvas.setStrokeColor(colors.HexColor("#CCCCCC"))
    canvas.setLineWidth(0.5)
    canvas.line(0.6 * inch, 0.55 * inch, width - 0.6 * inch, 0.55 * inch)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(
        width - 0.6 * inch, 0.38 * inch, f"Page {doc.page}"
    )
    canvas.drawString(
        0.6 * inch,
        0.38 * inch,
        f"Generated {dt.date.today().isoformat()}  •  GTM Strategy Builder",
    )
    canvas.restoreState()


def build_doc(path: Path, header_text: str, company: str) -> BaseDocTemplate:
    doc = BaseDocTemplate(
        str(path),
        pagesize=LETTER,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.95 * inch,
        bottomMargin=0.85 * inch,
        title=header_text,
        author="GTM Strategy Builder",
    )
    frame = Frame(
        doc.leftMargin,
        doc.bottomMargin,
        doc.width,
        doc.height,
        id="body",
    )

    def on_page(canvas, doc_):
        _draw_chrome(canvas, doc_, header_text, company)

    doc.addPageTemplates(
        [PageTemplate(id="default", frames=[frame], onPage=on_page)]
    )
    return doc


def cover_page(title: str, subtitle: str, company: str, styles: StyleKit) -> list:
    today = dt.date.today().strftime("%B %d, %Y")
    return [
        Spacer(1, 2.2 * inch),
        Paragraph(_escape(title), styles.cover_title),
        Paragraph(_escape(subtitle), styles.cover_subtitle),
        Spacer(1, 0.4 * inch),
        Paragraph(_escape(company), styles.cover_subtitle),
        Spacer(1, 0.2 * inch),
        Paragraph(today, styles.cover_meta),
        PageBreak(),
    ]


def toc_page(entries: list[tuple[str, str]], styles: StyleKit) -> list:
    flow = [Paragraph("Table of Contents", styles.h1), Spacer(1, 0.2 * inch)]
    for label, summary in entries:
        flow.append(Paragraph(f"<b>{_escape(label)}</b>", styles.toc_entry))
        if summary:
            flow.append(
                Paragraph(
                    f"<font color='#666666'>{_escape(summary)}</font>",
                    styles.toc_entry,
                )
            )
        flow.append(Spacer(1, 0.08 * inch))
    flow.append(PageBreak())
    return flow


# ---------------------------------------------------------------------------
# Three PDF builders
# ---------------------------------------------------------------------------


def read_step_file(tmp: Path, step: int, kind: str) -> str:
    """Read .tmp/step-N-{kind}.md. Return placeholder if missing."""
    candidates = sorted(tmp.glob(f"step-{step}-*-{kind}.md")) + [
        tmp / f"step-{step}-{kind}.md"
    ]
    for c in candidates:
        if c.exists() and c.stat().st_size > 0:
            return c.read_text(encoding="utf-8")
    return f"_(missing checkpoint: step-{step}-{kind}.md)_"


def build_pdf_1_prompts(tmp: Path, out: Path, company: str, styles: StyleKit) -> None:
    doc = build_doc(out, "Customized Prompts", company)
    flow = cover_page(
        "Customized Prompts",
        "Every prompt used in this run, with your company's data substituted",
        company,
        styles,
    )
    flow += toc_page(
        [(f"Step {n} — {label}", "") for n, label in STEPS],
        styles,
    )
    for n, label in STEPS:
        flow.append(Paragraph(f"Step {n} — {label}", styles.h1))
        flow.append(
            Paragraph(
                "<i>The exact prompt that was sent to Claude after variable substitution.</i>",
                styles.body,
            )
        )
        flow.append(Spacer(1, 0.1 * inch))
        prompt_md = read_step_file(tmp, n, "prompt")
        flow += md_to_flowables(prompt_md, styles)
        flow.append(PageBreak())
    doc.build(flow)


def build_pdf_2_outputs(tmp: Path, out: Path, company: str, styles: StyleKit) -> None:
    doc = build_doc(out, "Raw Research Outputs", company)
    flow = cover_page(
        "Raw Research Outputs",
        "Full output from each step in the GTM research chain",
        company,
        styles,
    )
    flow += toc_page(
        [(f"Step {n} — {label}", "") for n, label in STEPS],
        styles,
    )
    for n, label in STEPS:
        flow.append(Paragraph(f"Step {n} — {label}", styles.h1))
        flow.append(Spacer(1, 0.1 * inch))
        output_md = read_step_file(tmp, n, "output")
        flow += md_to_flowables(output_md, styles)
        flow.append(PageBreak())
    doc.build(flow)


def build_pdf_3_thesis(tmp: Path, out: Path, company: str, styles: StyleKit) -> None:
    doc = build_doc(out, "Executive GTM Thesis", company)
    flow = cover_page(
        "Executive GTM Thesis",
        f"Strategic go-to-market plan for {company}",
        company,
        styles,
    )
    thesis_md = read_step_file(tmp, 7, "output")

    # Pull a TOC from H2 headings in the thesis
    toc = []
    for line in thesis_md.splitlines():
        s = line.strip()
        if s.startswith("## "):
            toc.append((s[3:], ""))
    if toc:
        flow += toc_page(toc, styles)

    flow += md_to_flowables(thesis_md, styles)
    doc.build(flow)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="Build GTM Strategy PDFs")
    parser.add_argument("--company", required=True, help="Company name (used in headers and titles)")
    parser.add_argument("--tmp-dir", default=".tmp", help="Path to checkpoint directory")
    parser.add_argument("--output-dir", required=True, help="Path to write PDFs into")
    args = parser.parse_args()

    tmp = Path(args.tmp_dir)
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    if not tmp.exists():
        sys.stderr.write(f"ERROR: tmp dir not found: {tmp}\n")
        return 2

    styles = make_styles()

    pdf1 = out / "01-customized-prompts.pdf"
    pdf2 = out / "02-raw-outputs.pdf"
    pdf3 = out / "03-executive-thesis.pdf"

    print(f"Building {pdf1.name}...")
    build_pdf_1_prompts(tmp, pdf1, args.company, styles)
    print(f"Building {pdf2.name}...")
    build_pdf_2_outputs(tmp, pdf2, args.company, styles)
    print(f"Building {pdf3.name}...")
    build_pdf_3_thesis(tmp, pdf3, args.company, styles)

    print()
    print("Done. Three PDFs written to:")
    print(f"  {pdf1}")
    print(f"  {pdf2}")
    print(f"  {pdf3}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
