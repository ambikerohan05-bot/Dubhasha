# Working methods

Dubhasha ships no scripts. Each method below says what to produce and what to check; carry
it out with whatever tools the environment offers (a Word/docx skill, a spreadsheet skill,
your own short code, or by hand for small jobs). If no tool can read or write the file
format, say so plainly, work on the text, and tell the translator what was not preserved.

Five methods, used across the skills:

1. Segments – translate a Word file without touching its layout
2. Mechanical QA – machine-detectable checks on source/target segments
3. Glossary – the project glossary CSV and its operations
4. Style metrics – measurable evidence from a translator's samples
5. Edit rate – how much the translator changed a Dubhasha draft

---

## 1. Segments (Word route)

**Principle.** Only the text inside runs changes. Styles, numbering, tables, headers,
footers, footnotes, endnotes, text boxes, images, fields and page setup stay exactly as they
are. Never rebuild a document from scratch when its original file is available.

**Segments file** – keep the job's working state in `<job>.segments.json`:

```json
{"source_file": "Report.docx",
 "segments": [
   {"id": "d0:p12", "loc": "body", "style": "Heading 1",
    "source": "The <g1>Ministry</g1> said {1} that...", "target": ""}
 ]}
```

- One segment per paragraph that contains letters, in document order: main body first
  (including table cells and text boxes), then headers, footers, footnotes, endnotes.
- `loc` – body, header, footer, footnotes or endnotes. `style` – the paragraph style name.
- `<gN>…</gN>` – a stretch of runs with its own formatting (bold, italic, link, superscript,
  font). Adjacent runs with identical formatting form one group. A paragraph with a single
  formatting group needs no tags.
- `{N}` – a protected object inside the paragraph: image, field code, footnote or endnote
  mark, tab, break. It is kept and placed, never translated or deleted.
- `numeric_only: true` – a cell or line with only numbers; convert digits only if the
  profile asks for Devanagari numerals, otherwise copy as is.
- `fallback: true` – a duplicate copy of a text box (Word stores some twice); leave it empty
  and fill it from its twin when applying.
- Skip deleted text in tracked changes; ask the translator to accept or reject changes first.

**Translating.** Work in batches of 30–60 segments in document order so context carries.
Fill `target`; keep every tag exactly once and every placeholder exactly once. Tags may move
to follow Marathi word order – the formatting moves with them. Do not invent tags. A manual
line break inside a translation is written as `\n`. After each batch, count done and empty
segments so nothing is skipped.

**Applying.** Write the translations into a copy of the source file:
- A segment with one formatting group: put the whole target text in the first run of that
  group and remove the group's other runs.
- A segment with several groups or protected objects: put each `<gN>` text into the first
  run of group N, empty the group's other runs, and reorder runs to match the target; keep
  each protected object in its run, at the position its `{N}` now holds.
- An empty target keeps the source text (and is reported).
- Mirror the run's size, bold and italic to their complex-script counterparts
  (`w:szCs`, `w:bCs`, `w:iCs`) so Devanagari renders at the same size and weight.
- If the profile or client names a Devanagari font, set it as the complex-script font of
  each translated run (`w:rFonts/@w:cs`) and drop any complex-script theme font that would
  override it. Common choices: Nirmala UI, Mangal, Kokila, Kohinoor Devanagari,
  Noto Sans Devanagari. Set the complex-script language to `mr-IN` when asked.
- Report every problem found while applying: a tag used twice or missing, a placeholder
  lost, a segment left empty.

**Pairing an existing translation** (for QA or glossary building): extract paragraphs from
the source and the target in the same order and pair them into one segments file. If the
paragraph counts differ, say so and align manually by headings and numbering; note any
paragraph with no counterpart.

## 2. Mechanical QA

Input: a segments file (from extraction or pairing, or any list of id/source/target), the
glossary, and the profile's settings – numerals (Devanagari, international or either),
whether hyphens are allowed, and Latin-script terms to keep (product names, acronyms, UI
labels, units). Compare text with the tags removed unless the check is about tags.

| Code | Flag when |
|---|---|
| EMPTY | target is missing |
| UNTRANSLATED | target equals source, or has no Devanagari while the source has words |
| TAGS | a `<gN>` tag or `{N}` placeholder is lost, duplicated or invented |
| NUMBERS | a number in the source is missing or changed in the target – treat Devanagari and international digits as equal, and Indian and international comma grouping as equal |
| NUMERALS | the digit style differs from the profile's choice |
| LATIN | English words remain in the target (skip the keep-list) |
| URL | a URL or e-mail address is not carried over exactly |
| GLOSSARY | an approved or client term occurs in the source but its Marathi rendering is not in the target – allow for inflection by dropping one final vowel sign, anusvara or virama from the Marathi before matching |
| CONSISTENCY | identical source segments are translated differently |
| LENGTH | the target is under 50% or over 200% of the source's length (possible omission or addition) |
| PUNCT | counts of `? ! ( )` and quotation marks differ; double spaces; hyphens when the profile bans them |
| SPELLING | mixed Unicode forms of the same letter in one text: eyelash ra (`ऱ्` U+0931 vs `र्‍` with ZWJ), candra a (`ॲ` U+0972 vs `अॅ`) |

Write the result as `<job>.qa.md`: a count per code, then each issue with its segment id
and a short extract. These are leads, not verdicts – meaning is checked in the review pass.
Fix every EMPTY, TAGS, NUMBERS, URL and GLOSSARY issue, or record why it is correct.

## 3. Glossary

The project glossary is `dubhasha-glossary.csv`, UTF-8 with a byte-order mark so Excel
opens Devanagari correctly. The translator owns it.

Columns, in this order: `english, marathi, domain, status, note, source, added`

- `status`: **approved** (translator confirmed – always use), **client** (mandated by the
  client, publisher or department – never change), **proposed** (suggested by Dubhasha – use
  only after approval), **rejected** (do not use; kept so it is not proposed again).
- `marathi`: several accepted forms may be separated with ` / `.
- `added`: the date the row was added or last changed (YYYY-MM-DD).

Operations:
- **Create** – the header row only, if the file does not exist.
- **Add** – one row per English term and domain; if the term already exists in that domain,
  update that row instead of adding another – but never change a client row unless the new
  status is also client. Keep rows sorted by domain, then English. Show batch additions as a table and add only
  after the translator's yes.
- **Set status** – change one row's status (for example proposed → approved).
- **Find** – list every glossary term that occurs in a source file (Word, text, Markdown or
  segments), matching whole words case-insensitively, longest terms first. By default list
  approved and client terms; include proposed ones when asked. Apply every approved and
  client hit exactly.
- **Check** – report duplicate rows, rows with an empty Marathi field, and conflicts (the
  same English term with different approved or client Marathi in the same domain).
- **Show** – the table, optionally filtered by domain or status.
- **Export** – to `.xlsx` (one sheet, header row bold and frozen, column widths fitted) or to
  a Markdown table, for a client or co-translator.

## 4. Style metrics

From the translator's own Marathi samples (and, if given, the English originals in matching
order), count the following. They are evidence for the style profile, not verdicts: a rule
is written only after the translator confirms it.

- Words, sentences (split on `।` `.` `?` `!`), paragraphs; average and median sentence
  length in words; share of sentences over 25 words; sentences per paragraph.
- Numerals: groups of Devanagari digits vs international digits.
- Latin-script tokens per 1,000 words, and the 15 most frequent; English kept in brackets.
- Hyphens between words per 1,000 words; em and en dashes.
- Quotation marks: curly vs straight, double and single.
- Danda `।` vs full stop after Devanagari.
- Eyelash ra (`ऱ्` vs `र्‍`); candra a (`ॲ` vs `अॅ`, and `ऑ`).
- Nasal spelling: anusvara before a stop consonant (संबंध) vs nasal conjunct (सम्बन्ध).
- The passive करण्यात आले / येत / येईल / येणार per 1,000 words.
- Reporting verb: म्हणाले vs म्हणाला / म्हणाली.
- Word-choice pairs that differ between translators (for example common loanwords vs their
  Marathi equivalents); count each side.
- Exclamation and question marks.
- With originals: Marathi-to-English ratios of sentences, paragraphs and characters. A
  sentence ratio above 1.15 suggests the translator splits long English sentences; below 0.9,
  that they merge; about 1.0, that they mirror.

Keep the numbers in the project folder (`metrics.json` or a table in the notes) and quote
them as the evidence column of the profile.

## 5. Edit rate

Compare the Dubhasha draft with the translator's final (Word, text, Markdown or the targets
of a segments file). Normalise whitespace and align the paragraphs as a sequence (matching
paragraphs pair up; a paragraph with no counterpart counts as added or removed). Score each
aligned pair by character similarity:

| Band | Similarity |
|---|---|
| unchanged | 100% |
| light | 90% or more (a word or two, punctuation, spelling) |
| moderate | 70–90% (phrasing reworked) |
| heavy | under 70% (rewritten) |
| added / removed | the paragraph exists in only one file |

- **Ready-to-use rate** = (unchanged + light) ÷ aligned paragraphs.
- **Character accuracy** = similarity of the whole draft text to the whole final text.
- **Recurring substitutions**: word-level replacements (draft → final) within aligned
  paragraphs, most frequent first (up to 60). Those seen two or more times are the strong
  candidates. They are candidates for the style profile and
  glossary – never apply them without the translator's yes.

Write `edit-rate.md` with the counts per band, both rates, the heavy paragraphs (short
extracts) and the substitution list.
