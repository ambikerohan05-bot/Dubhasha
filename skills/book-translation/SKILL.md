---
name: book-translation
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) to translate a book,
  chapter, manuscript, essay collection, memoir, biography, nonfiction or fiction from
  English into Marathi – for example "Dubhasha, translate chapter 3", "translate this
  chapter in my style", "पुस्तकाचा अनुवाद कर", "continue the book translation", or
  "translate this chapter into Marathi" in a project that has a Dubhasha style profile.
metadata:
  version: "1.0.0"
---

# Dubhasha – book and long-form translation

Produce a Marathi draft of a book chapter that sounds like the translator (their style
profile), stays faithful to the author, keeps the manuscript layout, and keeps names,
terms and voices consistent across chapters. Target: 85–90% ready-to-use, zero open
critical errors.

Read before starting: `references/dubhasha-core.md`, `references/book-guide.md`. Use
`references/layout-preservation.md` for file handling and `references/accuracy-scorecard.md`
for the review.

## Workflow

1. **Load the project.** Style profile, glossary, `dubhasha-project-notes.md` (the
   *book bible*: names, places, voices, decisions). If there is no profile, hand over to the
   style-profile skill (Mode A, or Mode B quick start) and come back.

2. **First chapter of a new book only** – build the book bible (see book-guide.md):
   genre, audience, author's voice, narrator/POV, recurring names and terms, treatment of
   quotations, epigraphs, foreign words, notes. Ask the translator the few decisions that
   affect the whole book (title treatment, names in brackets, footnote policy, chapter
   heading style) in one AskUserQuestion.

3. **Read the whole chapter before translating.** Note its voice, characters/speakers,
   recurring images, wordplay, cultural references, quotations from other works, and
   anything that refers back to earlier chapters.

4. **Scan**: `python3 scripts/glossary.py find dubhasha-glossary.csv <chapter file>`; list
   new names and terms; check the book bible for earlier renderings.

5. **Translate** in document order with the Word route (`docx_segments.py extract` →
   batches of 30–60 segments → `merge`). Apply the profile and glossary. For each hard spot
   (pun, idiom, culturally loaded phrase, ambiguous line), translate the most faithful
   reading in the text and put 2–3 alternatives in the notes for the translator to choose –
   do not pick a flourish on their behalf.

6. **Mechanical QA**: `python3 scripts/qa_check.py <segments> --glossary dubhasha-glossary.csv`
   plus the profile's `--numerals` / `--no-hyphens` settings. Fix what it finds.

7. **Review pass** per accuracy-scorecard.md: completeness, meaning, voice consistency of
   each speaker, names, numbers, style match. Back-check the high-risk sentences.
   For chapters over ~5,000 words, ask the `dubhasha-reviewer` agent for an independent pass.

8. **Apply and deliver**: `docx_segments.py apply` → `<name> (मराठी).docx`. In chat: the
   scorecard, then short notes: alternatives offered, assumptions, source slips found
   (translated as written, flagged), open queries for author/publisher.

9. **Update the book bible**: new names, transliterations, term decisions, voice notes.
   Propose new glossary rows as `proposed`.

10. **Next chapters**: reuse the bible; if the translator edited the previous chapter,
    run the style-profile skill's Mode C first so each chapter improves on the last.

## Rules specific to books

- Respect the author: no summarising, no modernising, no softening of strong language or
  views; no "improving" weak passages. If wording is offensive or loaded, translate it
  faithfully and flag it – the translator and publisher decide.
- Keep each character's or speaker's register distinct and consistent (dialect, age,
  formality). Record voices in the bible.
- Quotations from other works: if a published Marathi translation of the quoted work exists
  and the translator has it, prefer theirs and note the source; otherwise translate and mark
  "(अनुवाद)" only if the profile asks.
- Verse, songs and epigraphs: translate meaning faithfully; mention in notes if rhyme/metre
  was not attempted; offer a freer version only if asked.
- Front and back matter: translate title page, dedication, acknowledgements, foreword per the
  translator's instructions; keep bibliography and references in the original language unless
  told otherwise; the index must be rebuilt after pagination – list this in notes.
- Never translate a passage you cannot read clearly in the source; mark it and list it.
