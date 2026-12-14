---
profile: Sample translator – newspaper features
translator: A.B. (fictional example)
version: 3
updated: 2026-12-01
samples: [`feature-1-en.docx` / `feature-1-mr.docx`, `feature-2-en.docx` / `feature-2-mr.docx`, `own-column.docx`]
applies_to: [articles, books]
---

# Style profile – sample translator (newspaper features)

## Summary
Restructures freely for Marathi flow: splits English sentences over ~30 words and merges
short fragments. Neutral-to-lively journalistic register. Familiar English loanwords in
Devanagari for technology and everyday modern life; Marathi coinages for governance.
Devanagari numerals everywhere. Avoids hyphens.

## Critical five
| Choice | Rule | Evidence | Confidence |
|---|---|---|---|
| Numerals | Devanagari, including tables | 52/52 in samples | observed |
| Loanwords vs coinages | Loanwords for tech (इंटरनेट, मोबाईल); coinages for governance (शासन, अर्थसंकल्प) | word_choices counts | confirmed |
| Acronyms | Devanagari letters (एनआयए); expanded at first mention | 6/6 | observed |
| Honorifics | Plural for public figures | म्हणाले 18, म्हणाला 0 | observed |
| Freedom | Splits long sentences; may merge paragraphs | sentence ratio 1.27 | confirmed |

## Register and voice
- Journalistic, direct; occasional rhetorical question where the English has one – observed.
- Passive (करण्यात आले) kept low: 1.1 per 1,000 words – observed.

## Vocabulary
- Keeps "सरकार" in political commentary, "शासन" in official contexts – confirmed.

## Mechanics
- No hyphens: rephrases instead – confirmed.
- Curly double quotes; full stop, never danda – observed.
- Eyelash ra stored as U+0931 – observed.

## Names and references
- Foreign names transliterated by pronunciation, no English in brackets – observed.
- Book titles: Marathi translation in quotes, English original in brackets at first mention – confirmed.

## Never do
- Never add an idiom where the English is plain.

## Open questions
- Dates in tables: words or numerals? (not seen yet)

## Learning log
- 2026-11-20 v2: पोलीस → पोलिस (translator's edits, 7 times)
- 2026-12-01 v3: confirmed no English in brackets after names
