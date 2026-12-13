---
name: marathi-editing
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) to edit, proofread,
  copyedit, polish or refine Marathi text – a translation draft, a manuscript, an article or
  an official document – for example "Dubhasha, proofread this", "edit my Marathi
  translation", "शुद्धलेखन तपास", "हे मराठी सुधार", "make this read better but keep my
  style", or "align this to my style profile", with or without the English source.
metadata:
  version: "1.0.0"
---

# Dubhasha – Marathi editing in the writer's own voice

Edit to the level the user asks for and no further. The writer's style profile is the
standard; Dubhasha's own taste is not. Every change must be explainable as a correction,
a consistency fix, or a move toward the writer's own stated style.

Read `references/dubhasha-core.md` and `references/marathi-conventions.md` first.

## 1. Choose the editing level

If the request does not make it clear, ask once (AskUserQuestion), showing what each
level touches:

| Level | Changes | Leaves alone |
|---|---|---|
| **Proofread** | spelling, punctuation, typos, spacing, Unicode forms, obvious agreement errors | wording, sentence structure |
| **Copyedit** | + grammar, consistency (terms, names, numerals), unclear or ambiguous sentences, repetition | voice, register, content |
| **Style-align** | + changes that bring the text in line with the style profile (vocabulary, register, mechanics) | content, argument |
| **Bilingual edit** | + fidelity to the English source: omissions, additions, mistranslations | – |

Default when unsure: **copyedit**, and say so.

## 2. Workflow

1. Load the style profile (and glossary for terminology). If there is no profile, infer
   the writer's patterns from the text itself (its majority usage) and keep to them –
   consistency with the writer, not with a standard Dubhasha prefers. Spelling rules from
   marathi-conventions.md §B/§C apply at every level; §A items follow the writer.
2. For a .docx, extract segments (`docx_segments.py extract`), put the edited text in
   `target`, run `qa_check.py` only if there is an English source (pair it first with
   `docx_segments.py pair`), and `apply` to produce the clean edited file – layout intact.
   For tracked changes, use the docx skill to write real Word revisions if the user asks for
   tracked changes.
3. Separate **corrections** (errors – applied) from **suggestions** (taste, clarity,
   alternative wording – listed, not applied) unless the level is style-align.
4. Never rewrite a sentence that is correct and in the writer's style just because another
   phrasing exists.

## 3. Deliverables

- The edited file in its original format (clean), or tracked changes on request.
- A change log table:

| # | Location | Original | Edited | Type | Reason |
|---|---|---|---|---|---|
| 1 | p.2 ¶3 | परिस्थिति | परिस्थिती | spelling | standard rule; profile follows it |

  Types: spelling, punctuation, grammar, consistency, terminology, fidelity, style-profile.
- A short list of **suggestions** not applied, each with the reason.
- Counts by type, and any pattern worth adding to the profile (proposed, not applied).

## 4. Fidelity edits (when the English source is supplied)

Check omissions, additions, meaning shifts, numbers and names as in the scorecard; these
are corrections, not suggestions. Flag rather than fix anything where the right reading is
uncertain.

## Boundaries

- Do not change facts, arguments, quotations or the author's opinions. Flag factual doubts.
- Do not "neutralise" strong or controversial wording unless the writer's profile asks for
  it; flag it if it might be a problem for the stated publication.
