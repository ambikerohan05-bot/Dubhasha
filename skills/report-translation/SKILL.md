---
name: report-translation
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) to translate a long
  structured document from English into Marathi with its layout preserved – an annual
  report, research report, policy paper, white paper, committee report, survey, tender,
  project report, newsletter or any document with sections, tables, figures, footnotes,
  annexures or a table of contents – for example "Dubhasha, translate this report",
  "अहवालाचा अनुवाद", "translate this 80-page report keeping the format".
metadata:
  version: "1.0.1"
---

# Dubhasha – long reports with layout preserved

Long documents fail in three ways: drift (the same term rendered five ways by page 60),
loss (a table row, footnote or caption skipped) and broken layout. This skill prevents all
three with an inventory, a term base built before translation, section-by-section work and
QA after every section.

Read `references/dubhasha-core.md` and `references/report-guide.md`; use
`references/layout-preservation.md` and `references/accuracy-scorecard.md`.

## Workflow

1. **Load** profile, glossary, notes. Confirm the deliverable format (normally the source's
   own format) and any client style sheet.
2. **Inventory** (write it to the job notes – QA checks against it):
   pages, words, sections and heading levels, tables (count, size), figures and charts
   (editable or image), footnotes/endnotes, boxes/callouts, TOC, list of abbreviations,
   annexures, references/bibliography, cross-references.
3. **Term base before translation**:
   - Translate the list of abbreviations and the glossary section of the report first.
   - Extract recurring terms (top 40–60 by frequency) and all organisation/programme/scheme
     names; run a glossary find (`working-methods.md` §3); propose renderings for the rest; get the translator's
     approval on the key ones.
   - Settle how to treat names of schemes, ministries, committees and reports (translated,
     transliterated, English in brackets) – official Marathi names where they exist.
4. **Plan the run**: split by top-level section; estimate effort (≈ segments per section).
   For very long reports, tell the translator the plan and deliver the first section as a
   sample before continuing, so they can redirect early.
5. **Translate section by section** with the Word route. After each section run
   mechanical QA (`working-methods.md` §2) and fix issues before moving on. Keep a running list of new terms.
6. **Cross-document consistency**: executive summary vs body figures; table headers vs text
   references; captions vs list of figures; cross-references ("Table 4.2", "Annexure B").
7. **Review** per the scorecard; for reports over ~5,000 words, ask the `dubhasha-reviewer`
   agent for an independent pass on a sample of sections plus all tables and the executive
   summary.
8. **Deliver**: translated file; scorecard; notes covering fields to update (TOC, list of
   tables/figures, index), images/charts with English text (page numbers), assumptions,
   source inconsistencies (e.g. a figure differing between summary and table – flagged,
   not fixed), and proposed glossary additions.

## Rules

- Numbers in tables are data: copy exactly; change digit script only if the profile says
  so for tables too.
- Never summarise or shorten, including repetitive annexures and legal boilerplate.
- Keep heading numbering (1, 1.1, 1.1.1) and caption numbering identical.
- Bibliography, references and citations stay in the original language unless instructed.
- Footnote marks stay attached to the same word or sentence in Marathi.
