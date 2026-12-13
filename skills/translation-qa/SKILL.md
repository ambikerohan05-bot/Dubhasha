---
name: translation-qa
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) to check, review, QA or
  score an English-to-Marathi translation – "Dubhasha, QA this translation", "check the
  Marathi against the English", "find omissions", "check numbers and names", "how accurate
  is this translation", "score this draft", "तपासणी कर" – or to measure how much a
  translator changed a Dubhasha draft ("here's my final version, how much did I change?").
metadata:
  version: "1.0.0"
---

# Dubhasha – translation QA and accuracy score

Give the translator a reliable answer to two questions: *Is anything wrong or missing?*
and *How close is this to ready?* Work from evidence: mechanical checks first, then a
segment-by-segment review, then a scorecard. Report findings neutrally; style differences
are measured against the translator's profile, not Dubhasha's taste.

Read `references/dubhasha-core.md` and `references/accuracy-scorecard.md` first.

## A. QA of a translation (source + target)

1. **Get the pair into segments.**
   - Dubhasha job: use the job's `segments.json`.
   - Two Word files with the same layout: `python3 scripts/docx_segments.py pair SOURCE.docx TARGET.docx qa.segments.json`.
     If it warns that paragraph counts differ, align manually (by headings and numbering)
     and write the segments JSON yourself.
   - PDF/text: extract both and align by paragraph; note any paragraph with no counterpart.
2. **Mechanical checks**:
   `python3 scripts/qa_check.py qa.segments.json --glossary dubhasha-glossary.csv --numerals <profile> [--no-hyphens] [--keep-latin "..."] --report qa-mechanical.md`
3. **Review every segment** with the method in accuracy-scorecard.md (completeness,
   meaning, numbers, terminology, language, style match, layout). Record each issue:
   segment id/location, category, severity, source extract, target extract, suggested fix.
   Treat mechanical flags as leads – confirm or dismiss each.
4. **High-stakes files** (legal, official, safety-critical, or > 5,000 words): ask the
   `dubhasha-reviewer` agent for an independent pass and merge its findings (remove
   duplicates; where you and the reviewer disagree on severity, take the higher and note it).
5. **Score**: readiness %, counts by severity and category, penalty per 1,000 words.
6. **Deliver**:
   - Scorecard in chat (format in accuracy-scorecard.md) + the 5 most important issues.
   - Full issue list as a file the translator can work through (a spreadsheet if there are
     many issues: columns location, category, severity, source, target, suggestion, status).
   - If the user asked for fixes too: a corrected file in the original format with fixes
     applied for critical and major issues; minors listed as suggestions unless asked.

## B. Measure the translator's edits (calibration)

When the translator shares their final version of a Dubhasha draft:
1. `python3 scripts/edit_rate.py <draft> <final> --report edit-rate.md`
2. Report the ready-to-use rate and character accuracy plainly, next to Dubhasha's
   pre-delivery estimate for that job (from project notes), and log both in
   `dubhasha-project-notes.md` under *Calibration log*.
3. Hand recurring substitutions to the style-profile skill (Mode C) as proposed updates.
4. If Dubhasha's estimates run consistently higher than measured rates, say so and score
   future jobs more strictly (note the gap in project notes).

## Rules

- A reviewer's preference is not an error. Mark style issues only against the profile or
  clear Marathi norms; put everything else under "suggestions".
- Never inflate the score. If the sample is too small (< 10 segments) say the percentage is
  indicative only.
- When the source itself has an error, record it as a source issue, not a translation error.
