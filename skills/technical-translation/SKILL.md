---
name: technical-translation
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) to translate technical
  documentation from English into Marathi – a user manual, user guide, setup guide,
  SOP, help file, release notes, product documentation, safety instructions, training
  material, UI strings or software resource files – for example "Dubhasha, translate this
  manual", "localize this guide into Marathi", "तांत्रिक दस्तऐवजाचा अनुवाद", or
  "translate these instructions into Marathi" in a project with a Dubhasha style profile.
metadata:
  version: "1.0.1"
---

# Dubhasha – technical manuals and documentation

Readers act on a manual, so the Marathi must be unambiguous, consistent and safe to
follow. Same instruction → same Marathi every time. The translator's profile decides
register and vocabulary; this skill adds the precision rules for technical text.

Read `references/dubhasha-core.md` and `references/technical-guide.md`; use
`references/layout-preservation.md` and `references/accuracy-scorecard.md`.

## Workflow

1. **Load** profile, glossary, notes. Ask once (if not already settled for the project):
   - Is the product's interface in English or in Marathi? If Marathi, ask for its string
     file or screenshots – UI labels must match exactly.
   - Instruction mood: करा / करावे / कृपया … करा (one for the whole document).
   - Keep technical terms in English, in Devanagari loanwords, or in Marathi coinages?
   - Audience: end users, technicians, officials?
2. **Inventory**: headings, procedures (numbered steps), warnings/cautions/notes, tables,
   UI labels, code/commands, placeholders, screenshots, cross-references, glossary/index.
3. **Build the term base first.** Extract recurring terms, UI labels and safety words; run
   a glossary find (`working-methods.md` §3); propose renderings for new ones as `proposed`, and ask the translator
   to approve the key ones (top 20 by frequency, all safety words) before full translation.
4. **Translate** with the matching route in `layout-preservation.md` (Word, Markdown/HTML/XML,
   resource files). Protect everything in the do-not-translate list (`technical-guide.md`).
5. **Mechanical QA** (`working-methods.md` §2) with a Latin keep-list of product names, UI labels kept
   in English, units and code tokens. Every placeholder and tag must survive.
6. **Review**: back-check every step that has a condition, a value, a negative or a warning.
   Check that numbered steps are still one action each and in the same order. Check
   consistency: identical source sentences → identical Marathi.
7. **Deliver** in the source format; scorecard; list of screenshots/images with English text;
   list of strings that may overflow UI space (Marathi longer than English by > 30%).

## Non-negotiable rules

- Never soften or reorder a safety message. DANGER / WARNING / CAUTION / NOTICE / NOTE map
  to fixed Marathi words agreed in the glossary and appear exactly as in the source position.
- Never translate code, commands, file names, paths, URLs, variables, placeholders, keys,
  API names, error codes, part numbers, model numbers, or units' symbols.
- Never convert units or values.
- Steps keep their numbers and one-action-per-step structure, even if the profile allows
  restructuring elsewhere.
- UI labels: if the UI is in English, keep the English label (optionally with Marathi in
  brackets, per profile) so users can find it on screen; if the UI is in Marathi, use the
  exact Marathi string.
