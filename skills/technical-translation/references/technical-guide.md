# Technical translation guide

## Do-not-translate list

- Code blocks, inline code, and commands with their options
- File names, paths, extensions, URLs, e-mail addresses
- Placeholders and variables: `{0}`, `{name}`, `{{count}}`, `%s`, `%d`, numbered printf placeholders (a percent sign, a number and a dollar sign before the letter), shell-style variables (a dollar sign before a name), `<tag>`
- Keys in JSON/YAML/.properties/.po files; XML/HTML element and attribute names
- Product, brand and trademark names (unless the client provides a Marathi brand name)
- Model numbers, part numbers, version numbers, error codes, standard numbers (ISO 9001, IS 1293)
- Unit symbols (mm, kg, kW, °C, V, Hz) – the number may change script per profile, the symbol stays
- Keyboard keys (Ctrl, Enter, Esc) unless the profile says otherwise

## Safety signal words – agree once per project

Propose candidates, let the translator choose, store as `approved` (domain `technical`):

| English | Candidates |
|---|---|
| DANGER | धोका |
| WARNING | इशारा / चेतावणी |
| CAUTION | सावधान / खबरदारी |
| NOTICE | सूचना |
| NOTE | टीप |
| IMPORTANT | महत्त्वाचे |
| TIP | उपयुक्त सूचना / टीप |

Keep their formatting (bold, capitals → bold in Marathi, icons, boxes). If a client or
standard specifies Marathi signal words, those are mandatory (`client` status).

## Procedures

- Each numbered step = one instruction. Keep the action verb in the agreed mood
  ("बटण दाबा" / "बटण दाबावे").
- Conditions first if the source puts them first ("If the light blinks, press Reset" →
  "दिवा लुकलुकत असल्यास, Reset दाबा").
- Results and expected outcomes stay separate from actions.
- Cross-references ("see section 4.2", "Figure 3") keep numbers; translate the words
  (विभाग ४.२ पाहा / आकृती ३) consistently.

## UI labels

| UI language | Rendering | Example |
|---|---|---|
| English UI | keep English label; optional Marathi gloss per profile | **Save** (जतन करा) क्लिक करा |
| Marathi UI | exact Marathi string from the product | **जतन करा** क्लिक करा |
| No UI (hardware) | translate the label on the device only if the device is labelled in Marathi | |

Bold/quote UI labels the way the source does.

## Consistency

Technical readers search and scan. Same English sentence → same Marathi sentence. Use the
qa_check CONSISTENCY report and fix differences unless context truly differs.

## Length and space

Marathi is often longer than English. For UI strings, tables and callouts, flag any target
more than ~30% longer than the source (character count) so the translator or developer can
shorten or adjust space. Never truncate meaning to fit.

## Resource and structured files

- Translate values only; validate the file after translation (JSON parses, XML well-formed,
  .po msgstr filled, plural forms kept).
- Keep escape sequences (a backslash before a letter or quote), character entities (an ampersand,
  a name and a semicolon) and markup inside strings.
- Keep string order and comments.
