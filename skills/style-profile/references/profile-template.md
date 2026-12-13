# Style profile template

Save as `dubhasha-style-profile.md` (or `dubhasha-style-<name>.md`) in the translator's
working folder. Keep it readable: the translator should be able to open and edit it by hand.
Every rule has evidence and confidence. Keep it under ~2 pages; detail belongs in the glossary.

```markdown
---
profile: <Name> – general            # or – legal / – Publisher X / – Book title
translator: <name or initials>
version: 1
updated: <YYYY-MM-DD>
samples: [<file names analysed>]
applies_to: [books, reports]          # document types this profile covers
---

# Style profile – <Name>

## Summary (5 lines max)
<Plain description of how this translator works, e.g. "Mirrors English sentence order
closely in reports; restructures freely in books. Prefers Marathi coinages for official
terms, English loanwords for technology. Devanagari numerals throughout.">

## Critical five
| Choice | Rule | Evidence | Confidence |
|---|---|---|---|
| Numerals | Devanagari everywhere incl. tables | 46/48 in samples | observed |
| Loanwords vs coinages | Coinages for governance; loanwords for tech | शासन 12, सरकार 0; कॉम्प्युटर 3, संगणक 0 | observed |
| Acronyms | Devanagari letters; expand at first use | "राष्ट्रीय तपास संस्था (एनआयए)" | confirmed |
| Honorifics | Plural for all public figures | म्हणाले 21, म्हणाला 0 | observed |
| Freedom | Splits English sentences > 30 words | sentence ratio 1.24 | observed |

## Register and voice
- <rule> – <evidence> – <confidence>

## Vocabulary
- <rule> – <evidence> – <confidence>

## Mechanics (punctuation, spelling, Unicode)
- <rule> – <evidence> – <confidence>

## Names and references
- <rule> – <evidence> – <confidence>

## Layout
- <rule> – <evidence> – <confidence>

## Document-type overrides
### Legal / official
- <rule>
### Technical
- <rule>

## Never do
- <things the translator explicitly rejects, e.g. "never add idioms the English doesn't have">

## Open questions
- <mixed or unknown items to settle when they come up>

## Learning log
- <YYYY-MM-DD> v2: <what changed and why, e.g. "पोलीस → पोलिस (translator's edits, 7 times)">
```

Rules for updating
- Increase `version` and add a learning-log line for every approved change.
- Never delete a confirmed rule without the translator's instruction; mark superseded rules
  "(replaced <date>)" in the log instead.
- One-off instructions for a single job go in project notes, not the profile.
