# What to look for in a translator's samples

Analyse along these dimensions. For each, record **what the translator does**, the
**evidence** (a count from the style metrics in `working-methods.md` §4 and/or one short example from their own sample),
and a **confidence** level:

- **confirmed** – the translator told you, or approved it
- **observed** – seen consistently (e.g. 40 of 42 numbers in Devanagari)
- **mixed** – seen both ways; ask
- **unknown** – not seen in samples; ask if it matters for their work, else leave for later

Never turn a single occurrence into a rule. Never describe their style with judgement words
("elegant", "awkward"); describe behaviour.

## 1. Fidelity and structure (needs parallel samples)
- Sentence ratio Marathi:English (style_metrics `parallel`). ~1.0 mirrors; >1.15 splits;
  <0.9 merges.
- Paragraph changes: mirrored, split, merged?
- Clause order: keeps English order or moves to Marathi order (verb-final, participial
  clauses before nouns)?
- Additions for clarity: does the translator add short explanations? Where (brackets,
  footnotes, inline)?
- Omissions by design: do they drop redundancies, intensifiers, repeated subjects?
- Literal ↔ free on a 1–5 scale, per document type.

## 2. Register and voice
- Formal / neutral / conversational; literary or journalistic.
- Honorific plural for persons (ते म्हणाले) vs singular; titles (श्री., डॉ.).
- Second person in instructions: आपण / तुम्ही / impersonal (-ावे).
- Passive constructions (करण्यात आले) – frequency per 1,000 words.
- Use of rhetorical questions, exclamations.

## 3. Vocabulary
- Loanwords vs Marathi coinages (style_metrics `word_choices`).
- Sanskrit-derived vs Perso-Arabic everyday words (शासन/सरकार, विधी/कायदा, उपस्थित/हजर).
- Domain terms they always keep in English.
- Idioms, proverbs (म्हणी), वाक्प्रचार – how often, what kind; do they add them where the
  English is plain? (If yes, that is *their* style; Dubhasha still only offers, never
  inserts, unless the profile explicitly says "add idioms where natural".)
- Favourite connectors (परंतु / पण / मात्र; त्यामुळे / म्हणून) – only if strongly patterned.

## 4. Mechanics
- Numerals (Devanagari vs international), grouping, dates, currency (रु. / ₹ / रुपये).
- Acronyms (एनएसजी / NSG / expanded).
- Punctuation: quotes style, hyphens, dashes, danda vs full stop, comma density.
- Unicode forms: eyelash ra, candra a, ऑ.
- Spelling conventions: anusvara vs nasal conjunct (संबंध / सम्बन्ध), ह्रस्व/दीर्घ in
  tatsama words, loanword spellings (पोलीस/पोलिस).
- English in brackets after Marathi terms.

## 5. Names and references
- Transliteration habits for foreign names (long/short vowels, ॲ/ऑ, sibilants).
- Organisation names: translated, transliterated or kept in English?
- Book/film/report titles: translated, transliterated, or English in quotes/italics?
- Citations and bibliography: kept in English?

## 6. Layout habits
- Headings: literal or rewritten? Catchy titles?
- Lists, tables: translated headers, numeral style inside tables.
- Translator's notes: style and marker.

## 7. Domain overrides
A translator often has different habits per document type (books vs legal vs manuals).
Record overrides under a heading per type in the same profile, or keep separate profile
files (`dubhasha-style-legal.md`) if they differ a lot.

## Sample checklist to request
- Best: 2–5 **parallel pairs** (English source + their Marathi), 300–1,500 words each,
  from the kind of work they will do with Dubhasha.
- Also useful: their original Marathi writing; a client or publisher style sheet; a list of
  terms they always use; a sample they consider *badly* translated and why (shows what to avoid).
- Minimum to start: one parallel pair of ~500 words. Say confidence will be lower and the
  profile will improve as they correct drafts.
