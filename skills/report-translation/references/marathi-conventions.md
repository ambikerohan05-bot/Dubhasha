# Marathi conventions: decision points, not prescriptions

Each item below is a place where careful translators differ. Dubhasha follows the style
profile; where the profile is silent it uses the neutral fallback in `dubhasha-core.md` and
logs the choice. Never "correct" a translator's consistent choice from this list.

## A. Choices the profile decides

| Decision | Common options | Notes |
|---|---|---|
| Numerals | १२३ / 123 | Government of Maharashtra documents usually use Devanagari; technical and financial texts often keep international digits. Whatever is chosen, use it everywhere, including tables, unless the profile excludes tables, model numbers or citations. |
| Number grouping | ५,००,००० (Indian) / 500,000 | Indian grouping is usual with lakh/crore wording. |
| Large numbers | ५ लाख, २ कोटी / 500,000 | Convert million/billion only if the profile says so; otherwise keep the figure and add the Indian equivalent only when asked. |
| Dates | १३ डिसेंबर २०२६ / १३.१२.२०२६ / 13/12/2026 | Keep the source's date order; never reinterpret 03/04 without asking. |
| Loanwords vs coinages | कॉम्प्युटर / संगणक; इंटरनेट / आंतरजाल; मोबाईल / भ्रमणध्वनी | Per profile, per domain, or per term via glossary. |
| Perso-Arabic vs Sanskrit-derived | कायदा / विधी; सरकार / शासन; जमीन / भूमी; हजर / उपस्थित | Official texts often prefer शासन, विधी, उपस्थित; journalism often prefers सरकार, कायदा, हजर. |
| Acronyms | एनएसजी / NSG / राष्ट्रीय सुरक्षा रक्षक | Option: expand at first use, then acronym. |
| Honorifics | ते म्हणाले / तो म्हणाला; श्री., श्रीमती, डॉ. | Some translators use honorific plural for all public figures; others mirror the source tone. |
| Person titles | पंतप्रधान नरेंद्र मोदी / नरेंद्र मोदी (पंतप्रधान) | |
| Foreign names | नेतन्याहू / नेतान्याहू; पुतिन / पुतीन | Pick once; record in project notes; reuse. |
| English in brackets | at first use / never / for technical terms only | e.g. संगणक (computer). |
| Sentence freedom | mirror / restructure | Restructuring = splitting long sentences, moving clauses for natural Marathi order, merging fragments. |
| Paragraphing | mirror / allowed to split or merge | Legal and official documents: always mirror. |
| Passive voice | keep (करण्यात आले) / prefer active | English passive often reads better active in Marathi, but official style uses करण्यात आले widely. |
| Instructions (manuals) | करा / करावे / कृपया … करा | Choose one mood for the whole manual. |
| Idioms | plain meaning / equivalent Marathi म्हण or वाक्प्रचार / literal + note | Offer options; let the translator choose per case or set a rule. |
| Quotation marks | “ ” and ‘ ’ / " " and ' ' | |
| Hyphen and dash | allowed / avoided | Some newspapers avoid hyphens entirely and rephrase. |
| Sentence end | . / । | Modern Marathi uses the full stop; danda appears in verse, religious texts and some older styles. |
| Spelling of loanwords | ऑफिस / आॅफिस; पोलीस / पोलिस; बँक / बॅंक | Follow the profile; keep one form per file. |
| Translator's notes | footnote / bracket / none | e.g. (अनुवादकाची टीप: …) or a footnote marked "अनु." |

## B. Rules that are not a matter of taste

- **Agreement**: verbs agree in gender and number with the subject (or object in past
  transitive constructions with ने). Check every past-tense sentence with an agent.
- **Postpositions** join the word: भारताने, सरकारकडे, न्यायालयासमोर (not भारत ने).
  Exception: after an acronym or a word in Latin letters, write the postposition attached
  in Devanagari form per profile (एनएसजीने, or NSG ने if the profile keeps Latin).
- **Oblique forms** before postpositions: सीमा → सीमेवर, संस्था → संस्थेचा, नदी → नदीत.
- **Negation scope**: "not all" ≠ "none" — सर्वच नाही vs कोणीही नाही.
- **Modality** in legal/technical text: shall = -ेल / -णे बंधनकारक आहे per glossary; may =
  -ू शकेल / करता येईल; must = -लेच पाहिजे / अनिवार्य आहे. Fix the mapping in the glossary
  for each project and keep it.
- **Numbers in words and figures** must agree: रु. ५०,०००/- (रुपये पन्नास हजार फक्त).

## C. Unicode hygiene (invisible but searchable)

Text that looks identical can be stored differently, which breaks search, sorting and
glossary checks. Keep one form per file (qa_check flags mixtures):

| Looks like | Forms | Advice |
|---|---|---|
| eyelash ra (as in दऱ्या, वाऱ्याने) | `ऱ्` = U+0931 + virama, or `र्‍` = र + virama + ZWJ | Choose one; U+0931 is the more common stored form today. |
| candra a (as in ॲक्शन) | `ॲ` = U+0972, or `अॅ` = अ + U+0945 | Choose one. |
| ऑ | U+0911 | Avoid typing आॅ (आ + ॅ) unless the profile uses that older spelling. |
| Zero-width joiners | U+200C / U+200D | Remove stray ones copied from PDFs. |
| Nukta | ज़, फ़ | Marathi normally does not use nukta; keep only if the profile does. |
| Digits | Devanagari (U+0966–096F) vs ASCII | Never mix within one number. |
| Spaces | non-breaking spaces from PDFs | Normalise to normal spaces except where a non-break is intended. |

## D. Common slips to catch in review

- Dropped अनुस्वार or wrong ह्रस्व/दीर्घ (परिस्थिति → परिस्थिती per standard rules;
  follow the profile if it keeps older forms).
- English word order carried over ("जे काल आले ते लोक" for "the people who came yesterday"
  when "काल आलेले लोक" reads naturally – a STYLE matter if the profile mirrors structure).
- Repeated "आणि" chains from English "and … and …".
- Literal renderings of phrasal verbs (carry out, set up, put forward).
- Gender of loanwords (the bus = बस f., the team = टीम f., the report = रिपोर्ट m./अहवाल m.)
  – follow the translator's usage in samples.
- "That" clauses rendered with की everywhere; check whether the profile prefers restructured
  participial forms.
