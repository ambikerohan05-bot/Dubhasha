---
name: style-profile
description: >
  This skill should be used when the user asks Dubhasha (दुभाषा) to "learn my style",
  "analyse my translation samples", "set my tone", "create my style profile", "update my
  style profile", "learn from my edits", "here are my samples", "माझी शैली शिका",
  "set up Dubhasha", "start a new Dubhasha project", or shares English–Marathi sample pairs
  so future translations sound like the translator. Also used when a Dubhasha translation
  job starts and no style profile exists yet, and when the translator returns an edited
  draft so Dubhasha can measure the edit rate and propose profile updates.
metadata:
  version: "1.0.0"
---

# Dubhasha – learn and maintain the translator's style

Build a style profile that describes how *this* translator writes Marathi, so every Dubhasha
draft follows their voice instead of a house style. Read `references/dubhasha-core.md`
first (principles, project files, order of authority).

## Mode A – new profile from samples

1. **Set up the project files.** Find the translator's working folder (see core rules).
   Check for an existing `dubhasha-style-*.md`; if one exists, switch to Mode C unless they
   want a separate profile (client, book or genre). Create `dubhasha-glossary.csv`
   (`python3 scripts/glossary.py init dubhasha-glossary.csv`) and
   `dubhasha-project-notes.md` if missing.

2. **Ask for samples** (one message, not a questionnaire). Use the checklist at the end of
   `references/style-dimensions.md`: best is 2–5 parallel pairs (English + their Marathi)
   from the kind of work they will do; also welcome their original Marathi, a client style
   sheet, a term list, and any "what I dislike" examples. Ask which document types the
   profile should cover. If they want to start translating immediately with no samples,
   ask the critical five (core rules §4) in one AskUserQuestion, write a provisional
   profile (confidence: confirmed for answered items, unknown for the rest) and move on.

3. **Measure.** Run
   `python3 scripts/style_metrics.py <marathi samples> --source <english originals> --json metrics.json`
   (omit `--source` if there are no originals). Keep pairs in matching order.

4. **Read closely.** Go through the samples against every dimension in
   `references/style-dimensions.md`. For parallel pairs, align a few paragraphs and note
   how the translator handles: long sentences, idioms, names, acronyms, numbers, passives,
   additions/omissions, headings. Quote at most one short example (a few words) per rule,
   from the translator's own text.

5. **Separate evidence from guesses.** Label each finding confirmed / observed / mixed /
   unknown. A pattern needs several consistent occurrences to be "observed".

6. **Confirm the uncertain points.** Ask the translator about every *mixed* item and any
   *unknown* item from the critical five – one AskUserQuestion with up to 4 questions,
   showing the evidence ("Samples use both पोलीस (5) and पोलिस (4) – which is yours?").
   Do not ask about things the samples already settle.

7. **Write the profile** with `references/profile-template.md`. Describe behaviour, never
   judge it. Keep it short; terms go to the glossary instead.

8. **Seed the glossary.** From the parallel pairs, list domain terms the translator rendered
   consistently, and add them with
   `python3 scripts/glossary.py add dubhasha-glossary.csv "<en>" "<mr>" --domain <d> --status approved --source "<sample file>"`
   only after showing the list and getting a yes (they come from the translator's own work,
   so a single yes for the list is enough). Unclear ones go in as `--status proposed`.

9. **Calibrate.** Offer a short test: translate ~150–250 words of a new passage they choose,
   using the profile, and ask them to mark what does not sound like them. Turn each
   correction into a profile change (Mode C). One round usually lifts the match noticeably.

10. **Deliver**: the profile file (and glossary) saved in their folder, plus a 5–8 line
    summary in chat of what Dubhasha learned and what is still open.

## Mode B – quick start (no samples yet)

Ask the critical five, write a provisional profile, note in its *Open questions* that it is
provisional, and suggest sending samples after the first job. Then continue with the
translation skill the user asked for.

## Mode C – learn from edits and corrections

Trigger: the translator returns an edited version of a Dubhasha draft, gives corrections
in chat ("I never use ऑफिस"), or asks to update the profile.

1. If an edited file is available, run
   `python3 scripts/edit_rate.py <dubhasha draft> <translator's final> --report edit-rate.md`.
2. Record the ready-to-use rate and character accuracy in `dubhasha-project-notes.md`
   under *Calibration log* (date, file, Dubhasha's pre-delivery estimate, measured rate).
3. Group the recurring substitutions: (a) term choices → glossary candidates;
   (b) mechanics/register/structure patterns → profile candidates; (c) one-off content
   fixes → ignore (they are corrections of errors, not style).
4. Show the proposed changes as a short list and apply only what the translator approves.
   Bump the profile version and add learning-log lines.
5. If the measured rate is below 85%, name the main causes (e.g. "register too formal in
   dialogue; 11 of 19 heavy edits") and propose the profile change that addresses them.

## Mode D – several profiles

A translator may keep `dubhasha-style-general.md` plus overrides per client, book or
document type. At the start of a job, if more than one profile exists and the job does
not make the choice obvious, ask which one applies. A client style sheet always outranks
the translator's own profile for that client's jobs.

## Boundaries

- The profile describes the translator. Do not add rules from Dubhasha's preferences or
  from "standard practice" unless the translator confirms them.
- Do not store personal information about the translator in the profile beyond a name or
  initials.
- Samples remain the translator's; quote only short fragments as evidence.

## References and scripts

- `references/dubhasha-core.md` – principles, project files, authority order, critical five
- `references/style-dimensions.md` – what to analyse and what samples to request
- `references/profile-template.md` – profile format and update rules
- `references/marathi-conventions.md` – the decision points a profile can settle
- `examples/sample-style-profile.md` – a filled-in profile for a fictional translator
- `scripts/style_metrics.py` – measurable evidence from samples
- `scripts/edit_rate.py` – draft vs final comparison and recurring substitutions
- `scripts/glossary.py` – create and seed the project glossary
