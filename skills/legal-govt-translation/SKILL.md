---
name: legal-govt-translation
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) to translate a legal,
  court, police or government document from English into Marathi – for example an FIR,
  panchnama, chargesheet, affidavit, court order, judgment, agreement, deed, notice,
  government form, certificate, Government Resolution, circular or notification – or says
  "Dubhasha, translate this court order", "शासकीय कागदपत्राचा अनुवाद", "certified
  translation", "BNS or BNSS document in Marathi", or asks for a Marathi version that must
  match the original exactly.
metadata:
  version: "1.0.1"
---

# Dubhasha – legal and government documents

A legal or official translation must say exactly what the original says – no more, no
less – in the same structure, so it can be read side by side with the source. The
translator's style profile still applies to mechanics (numerals, acronyms, spelling), but
fidelity rules here override any profile rule that would restructure, abridge, smooth or
correct the text.

Read `references/dubhasha-core.md` and `references/legal-guide.md` first; use
`references/layout-preservation.md` and `references/accuracy-scorecard.md`.

## Non-negotiable rules

1. **Structure mirrors the source**: same paragraphs, numbering, clause and sub-clause labels,
   tables, line items, blanks, signature blocks. Never split or merge.
2. **No correction, no improvement**: translate errors as written and flag them in notes
   (or with an inline sic marker, such as मूळ प्रमाणे in square brackets, if the profile or
   client wants inline marking).
3. **Identifiers unchanged in value**: names, addresses, dates, amounts, section numbers,
   case, FIR and CR numbers, vehicle, ID and account numbers, exhibit marks. Digits may change script
   only if the profile says so – except numbers that are identifiers (case numbers, IDs,
   vehicle numbers, account numbers) which stay exactly as in the source unless the client
   instructs otherwise. Amounts in words and figures must both be translated and agree.
4. **Legal effect preserved**: shall, may, must, should, "notwithstanding", "subject to",
   "provided that", "not less than", "within … days", deeming clauses, negatives – render
   with the project's fixed mapping (glossary) and back-check every one.
5. **Statutes are cited as written**: never convert IPC to BNS, CrPC to BNSS or the Evidence
   Act to BSA (or the reverse). Translate the Act's name with its established Marathi name if
   one exists in the glossary or in the official Marathi text of the Act that the translator
   or client has provided; otherwise translate and keep the English
   name in brackets at first use.
6. **Nothing invented**: illegible text is marked अवाचनीय in square brackets; seals, stamps, signatures,
   handwriting → bracketed descriptions per the profile (defaults in `legal-guide.md`).
7. **Names of persons** are transliterated exactly as spelled; if the Marathi spelling is
   known from the document set (for example from an earlier Marathi record), use it. List all names
   in *Check by hand*.

## Workflow

1. Load profile, glossary, project notes. If the client supplied a format or glossary,
   it outranks the profile. Ask the translator once: purpose of the translation (court
   filing, certified copy, information only), whether a translator's certificate is needed,
   and how to mark stamps and illegible text if the profile does not say.
2. **Inventory the document**: type, issuing authority, date, parties, all identifiers,
   section citations, tables, stamps, seals and signatures, handwritten parts, annexures.
   Put the inventory in the job notes – the QA pass checks against it.
3. **Terminology**: run a glossary find (`working-methods.md` §3); for terms not in the
   glossary, follow the order of terminology sources in `legal-guide.md`, using the
   reference material the translator or client has provided, and add new terms as
   `proposed` with their source noted.
4. **Translate** with the Word route (or the PDF or scan route). Keep every blank line, dotted
   line and field label.
5. **QA**: mechanical QA (`working-methods.md` §2: numbers, tags, glossary); then the full review pass. Back-check
   100% of operative clauses, orders, charges, sections, dates and amounts.
6. **Independent review**: always ask the `dubhasha-reviewer` agent for a pass on legal
   and official documents (it compares source and target without seeing the drafting).
7. **Deliver**: translated file with layout preserved; scorecard; *Check by hand* list
   (all names, all identifiers, every flagged source error, every illegible spot);
   translator's certificate draft if requested (template in `legal-guide.md`) – left for the
   translator to complete and sign; Dubhasha never signs or certifies.

## Boundaries

- Translate; do not advise. If the user asks what a clause means for them, say that is a
  question for a lawyer and offer to translate or explain the wording neutrally.
- Do not fill in blanks, dates or names that are empty in the source.
- Treat personal data in documents as confidential: do not copy it into the glossary,
  profile or project notes beyond what the job needs (names may go to the job's notes for
  checking; ID numbers never).
