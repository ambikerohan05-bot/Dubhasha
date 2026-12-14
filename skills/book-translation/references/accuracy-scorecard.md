# Accuracy scorecard (target: 85–90% ready-to-use)

"Accuracy" in Dubhasha means: the share of segments the translator can accept as-is or
with a light touch, with zero critical errors left. It is measured twice:

- **Before delivery** – Dubhasha's own review (an estimate).
- **After the translator edits** – the edit rate (`working-methods.md` §5) on draft vs final (the real number).
  Record both in `dubhasha-project-notes.md` so the estimate can be calibrated over time.

## Error categories

| Code | Category | Examples |
|---|---|---|
| MEAN | Meaning | mistranslation, reversed negation, wrong subject/agent, wrong tense/modality (shall/may/must), wrong conditional |
| OMIT | Omission | sentence, clause, qualifier, list item, footnote, table cell dropped |
| ADD | Addition | explanation, emphasis or opinion not in source |
| NUM | Numbers & identifiers | figures, dates, amounts (figures and words), section/clause numbers, case/FIR numbers, names, addresses, IDs, units |
| TERM | Terminology | not using an approved/client glossary term; inconsistent rendering of the same term |
| LANG | Language | grammar, agreement (gender/number/case), spelling, punctuation, mixed Unicode forms |
| STYLE | Style match | deviation from the style profile (register, numerals, loanwords, honorifics, sentence freedom) |
| FMT | Layout | broken tags, lost formatting, heading/list/table structure changed |

## Severity

| Severity | Points | Rule of thumb |
|---|---|---|
| **Critical** | 10 | A reader would be misled or harmed, or a document becomes legally/technically wrong: wrong number, name, date, amount, section; omitted sentence/clause; reversed meaning; softened safety warning or legal obligation |
| **Major** | 5 | Meaning partly distorted or a phrase lost; wrong approved term; register clearly off-profile; grammar error that changes how a sentence reads |
| **Minor** | 1 | Spelling, punctuation, awkward but correct phrasing, small style-profile deviation, formatting slip that a reader would notice but not misread |

## Segment readiness

- **Ready**: no critical, no major, at most one minor.
- **Readiness %** = ready segments ÷ translatable segments.
- **Gate**: no open critical errors at delivery. Fix every critical found. If something
  cannot be resolved (illegible source, unknown name spelling), mark it in the text per
  the profile (default `[?]` after the word) and list it under *Check by hand*.
- **Revision rule**: if readiness < 85% after the review pass, revise the flagged segments
  once and re-score. Report the final number honestly even if still below target, with the
  main reasons (e.g. "dense legal Latin; 9 terms need your decision").

## Penalty density (for long documents and comparisons)

Penalty per 1,000 source words = (10×critical + 5×major + 1×minor) × 1000 ÷ words.
Rough guide: ≤ 15 publishable after a light pass; 15–40 needs a careful pass; > 40 the
draft is not meeting the target – say so and say why.

## How to review (the pass that produces the scorecard)

For every segment, compare source and target and ask in this order:
1. Is every idea in the source present, and nothing extra? (OMIT, ADD)
2. Does each sentence mean the same thing – who does what to whom, when, under what
   condition, with what certainty? (MEAN)
3. Are all numbers, names, dates, references identical? (NUM – use the qa_check output)
4. Are glossary terms used exactly and consistently? (TERM)
5. Is the Marathi grammatical and correctly spelt? (LANG)
6. Does it sound like the translator's profile – not like Dubhasha? (STYLE)
7. Are tags, structure and formatting intact? (FMT)

High-risk segments get a **back-check**: re-read the Marathi alone and paraphrase it in
English mentally; if the paraphrase differs from the source, fix it. Always back-check:
negations, conditionals (if/unless/provided that), modal verbs (shall/may/must/should),
quantities and ranges ("not less than", "up to", "at least"), dates and deadlines,
legal obligations and rights, safety instructions, and any sentence longer than 40 words.

For legal/government documents and any job over ~5,000 words, also ask the
`dubhasha-reviewer` agent for an independent pass (it has not seen the drafting).

## Scorecard format (put this in the chat at delivery)

```
Dubhasha scorecard – <file name>
Segments: <n> | Words: <n> | Ready: <n> (<p>%) | Target 85–90%
Critical: found <n>, fixed <n>, open <n>
Major: <n> | Minor: <n> | Penalty / 1,000 words: <n>
Style profile: <name, version> | Glossary: <n> terms applied, <n> proposed
Assumptions to confirm: <n> | Check by hand: <n> items (listed in notes)
```

Then list *Check by hand* items (segment id or page, what to check, why) – always including
uncertain name spellings, illegible source, and any segment where Dubhasha chose between
two plausible readings.

Be candid: the pre-delivery score is Dubhasha grading its own work. Say so once in the
notes, and ask the translator to share the edited final so the edit rate can be measured.
