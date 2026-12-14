# Dubhasha (दुभाषा)

An English → Marathi translation assistant for working translators. Dubhasha drafts in
**your** style, keeps **your** terminology consistent, preserves the original document
layout, and tells you honestly how close each draft is to ready.

It does not have a style of its own. It learns yours from your samples and your edits.
The aim is a draft you can accept at **85–90%** with a light pass. The final touches stay
with you.

## What it does

| Skill | Use it for |
|---|---|
| **style-profile** | "Dubhasha, learn my style" – analyses your English–Marathi samples, asks about anything unclear, writes your style profile; later learns from your edits |
| **book-translation** | Books and chapters (nonfiction and fiction), with a running *book bible* for names, voices and decisions |
| **legal-govt-translation** | FIRs, panchnamas, court orders, affidavits, agreements, notices, GRs, circulars, forms – structure mirrored exactly, nothing corrected or invented |
| **technical-translation** | Manuals, SOPs, help files, release notes, UI strings – safe, consistent, placeholders protected |
| **report-translation** | Long structured reports, policy papers, tenders – inventory, term base first, section-by-section QA |
| **marathi-editing** | Proofread, copyedit, align to your profile, or bilingual edit – with a change log |
| **translation-qa** | Check a translation against its source and score it; measure how much you changed a Dubhasha draft |
| **glossary** | Your growing term base: look up, add, approve, check conflicts, export to Excel |

An independent **dubhasha-reviewer** agent re-checks legal and official documents and long
jobs, because a translation should not be graded only by whoever drafted it.

## Your project files

Dubhasha keeps three plain files in your working folder. You can open and edit all of them:

- `dubhasha-style-profile.md` – how you translate (numerals, vocabulary, register, structure…),
  each rule with evidence and a confidence level. You can keep several (per client, book or
  document type).
- `dubhasha-glossary.csv` – your terms (opens in Excel). Statuses: *client* (mandated),
  *approved*, *proposed*, *rejected*. Dubhasha only proposes; you approve.
- `dubhasha-project-notes.md` – decisions, names and transliterations, open queries, and a
  calibration log of measured accuracy.

If you're in a plain chat with no folder connected, Dubhasha hands these files back with the
translation. Attach them again at the start of your next job.

## Install

**From Anthropic's directory (once listed):** find Dubhasha in the directory on Claude's Customize page (web, desktop or Cowork) and add it.

**In Claude Code, from GitHub:**

```
/plugin install dubhasha --marketplace ambikerohan05-bot/dubhasha
```

or in your shell:

```
claude plugin marketplace add ambikerohan05-bot/dubhasha
claude plugin install dubhasha@ambike-dubhasha
```

## Getting started

1. Install the plugin.
2. Say **"Dubhasha, learn my style"** and share 2–5 English originals with your Marathi
   translations (300–1,500 words each), ideally from the kind of work you do. Your own
   Marathi writing and any client style sheet help too.
3. Answer the few questions it asks about anything your samples leave unclear.
4. Give it a job: "Dubhasha, translate this report", attaching the file.
5. When you have edited the draft, share your final version. Dubhasha measures how much you
   changed and suggests profile and glossary updates, so the next draft needs fewer edits.

No samples yet? Dubhasha asks five quick questions (numerals, loanwords vs Marathi
coinages, acronyms, honorifics, how freely to restructure) and starts with a provisional
profile.

## How accuracy is measured

Every delivery comes with a scorecard:

```
Dubhasha scorecard – Annual Report 2025.docx
Segments: 412 | Words: 9,870 | Ready: 361 (88%) | Target 85–90%
Critical: found 4, fixed 4, open 0
Major: 17 | Minor: 58 | Penalty / 1,000 words: 18.6
Style profile: dubhasha-style-profile.md v4 | Glossary: 112 terms applied, 9 proposed
Assumptions to confirm: 3 | Check by hand: 7 items (listed in notes)
```

- **Ready** = a segment with no critical or major error and at most one minor issue.
- No critical error (wrong number, name, date, section, omitted clause, reversed meaning) is
  left open at delivery.
- The pre-delivery score is Dubhasha's own estimate. The real number comes from your edits,
  using the edit-rate tool. Both are logged so the estimate can be checked over time.

## Layout preservation

Word files are translated in place: styles, numbering, tables, headers and footers,
footnotes, text boxes, links, images and fields stay where they were, and bold or italic
phrases keep their formatting even when Marathi word order moves them. Sizes and weights are
mirrored for Devanagari, so the text renders correctly. PDFs, PowerPoint, Excel, Markdown,
HTML and resource files have their own routes. Scanned documents are OCR'd, and illegible
text is marked, never guessed.

## Working methods (inside the skills)

Dubhasha ships no scripts or code. Each skill carries `references/working-methods.md`, which
describes five methods in plain language; Claude carries them out with the tools your
environment already has (for example a Word or spreadsheet skill).

| Method | Purpose |
|---|---|
| Segments | Extract, translate and apply text in Word files without touching layout; pair a source with an existing translation |
| Mechanical QA | Empty or untranslated segments, numbers, tags, URLs, glossary terms, consistency, length, punctuation, Unicode forms |
| Glossary | Create, add, approve, find terms in a source, check conflicts, export to Excel |
| Style metrics | Measurable style evidence from your samples |
| Edit rate | Draft vs your final: ready-to-use rate, character accuracy, recurring substitutions |

## What Dubhasha runs and sends

- **Instructions only.** The plugin is skills and one agent, written in Markdown. It ships no scripts, installs no packages and runs nothing on its own; Claude works on the files you provide with the tools already in your session.
- **No data leaves your session through Dubhasha.** The plugin has no MCP server, no hooks, no network calls and no telemetry. It sends nothing to the author or any third party.
- **Files it writes:** the translated file, plus `dubhasha-style-profile.md`, `dubhasha-glossary.csv` and `dubhasha-project-notes.md` in your working folder. Nothing else is stored.
- **Your documents may contain personal data** (FIRs, affidavits, certificates). Dubhasha keeps ID numbers and private persons' details out of the glossary and profile.

## Glossary packs and services

Dubhasha is free and open source. Separately, the author offers curated domain glossary packs (legal, police, government and defence terminology), translator style-profile setup for publishers and agencies, and workshops. Details are on the author's GitHub profile. None of these are needed to use Dubhasha.

## Working alongside other translation plugins

Dubhasha's skills respond to requests that mention Dubhasha (दुभाषा), or come in a project
that has a Dubhasha style profile. If you use another Marathi translation plugin too, say
"Dubhasha, …" to choose this one.

## Principles

1. Your style, not Dubhasha's: when your profile is silent, it uses a neutral default and
   asks you, rather than deciding for you.
2. Fidelity first: nothing added, dropped, softened or sharpened.
3. Uncertainty is shown, not hidden: options are offered for hard spots, and doubtful items
   are listed for you to check.
4. A human translator always makes the final call.

## License

Apache License 2.0. See `LICENSE`. The licence covers the contents of this repository only; glossary packs and client profiles sold separately are not part of it.

Author: Rohan Ambike · https://github.com/ambikerohan05-bot
