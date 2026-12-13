---
name: glossary
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) about terminology or the
  project glossary – "what's the Marathi for X", "how should I translate this term", "add
  this to my glossary", "approve these terms", "show my glossary", "export the glossary to
  Excel", "check my glossary for conflicts", "build a glossary from this translation",
  "शब्दकोश" – or when a Dubhasha job needs consistent English-to-Marathi renderings.
metadata:
  version: "1.0.0"
---

# Dubhasha – the growing project glossary

The glossary is the translator's own term base: a UTF-8 CSV (`dubhasha-glossary.csv`) in
their working folder that opens in Excel and grows with every job. It is the main tool for
consistency and therefore for accuracy. Dubhasha proposes; the translator approves.

Read `references/dubhasha-core.md`. Script: `scripts/glossary.py` (run with `--help`).

## Columns and statuses

`english, marathi, domain, status, note, source, added`

| Status | Meaning | Dubhasha may… |
|---|---|---|
| client | mandated by client/publisher/department | use only; never change or suggest replacing |
| approved | translator confirmed | use every time; suggest a change only with a reason |
| proposed | Dubhasha's suggestion | use in drafts **marked as proposed in the notes**; ask for approval |
| rejected | do not use | never use or re-propose |

Domains are free text; suggested set: general, legal, government, police, technical,
finance, defence, health, education, literary, plus a client or book name when terms are
specific to one job. Several accepted forms: separate with " / " in `marathi`.

## Tasks

**Look up a term** ("what's the Marathi for X?")
1. Check the glossary (`glossary.py show` / search the CSV). If present, give it with its
   status and note.
2. If absent: give 1–3 candidates with where each is used (official usage, journalism,
   technical convention) and what distinguishes them; recommend nothing beyond what the
   translator's profile implies (e.g. "your profile prefers coinages for governance terms,
   so (a) fits it"). Verify official terminology against a current source when possible.
3. Offer to add the chosen one.

**Add / approve**
`glossary.py add dubhasha-glossary.csv "<english>" "<marathi>" --domain <d> --status <s> --note "<n>" --source "<where it came from>"`
Batch additions: show a table first; approve in one go; then add. Use `set … --status approved`
for approval of existing proposed rows.

**Before a job**: `glossary.py find dubhasha-glossary.csv <source file>` – apply every
approved/client hit exactly; check proposed hits with the translator if they are frequent.

**After a job**: add new recurring terms as `proposed` (source: job file name); list them
in the delivery notes for approval.

**Build from an existing translation**: pair source and target
(`docx_segments.py pair`), extract consistent term pairs (same English term → same Marathi
in ≥ 2 places), show them in a table, add on approval with `--source "<file>"`.

**Maintain**: `glossary.py check` (conflicts, empty rows); merge duplicates on approval;
`glossary.py export dubhasha-glossary.csv dubhasha-glossary.xlsx` (or `.md`) for sharing
with a client or co-translator.

## Rules

- Never remove or alter client and approved rows without an explicit instruction.
- Record the source of every official term (document, publication, client).
- A term may differ by domain (e.g. "charge" in legal vs electrical); keep both, with notes.
- Do not put personal data (names of private persons, ID numbers) in the glossary.
