# Preserving the original layout

Deliver the translation in the source's own format with its layout intact. Translate text;
never rebuild a document from scratch when its original file is available.

The methods referred to here are described in `working-methods.md` (method 1 for Word
files, method 2 for QA). Carry them out with the tools your environment offers.

## Word (.docx) – the main route

1. Extract the source into a segments file (`<job>.segments.json`).
2. Translate the next 30–60 empty segments; fill their `target`. Repeat until no segment is
   empty.
3. Run mechanical QA with the profile's settings (numerals, hyphens, Latin keep-list) and
   the glossary; write `<job>.qa.md` and fix what it finds.
4. Apply the translations to a copy of the source: `<original name> (मराठी).docx`, with the
   Devanagari font set if the profile or client names one.

What the segment format means:
- `<g1>…</g1>` – a stretch with its own formatting (bold, italic, link, superscript, font).
  Keep every tag exactly once. Move tags to follow Marathi word order; the formatting moves
  with them. Do not add new tags.
- `{1}` – an image, field (page number, cross-reference), footnote mark or other object.
  Keep it; place it where it belongs in the Marathi sentence (footnote marks after the word
  they annotate).
- `numeric_only: true` – a cell or line with only numbers; convert digits only if the
  profile asks for Devanagari numerals, otherwise copy as is.
- `fallback: true` – a duplicate copy of a text box; leave empty, it is filled automatically.
- `loc` tells you where the text is: body, header, footer, footnotes, endnotes.

Covered: body text, tables, lists, headings, headers, footers, footnotes, endnotes, text
boxes, hyperlinks. Styles, numbering, page setup, images and fields stay untouched.
Sizes, bold and italic are mirrored to the complex-script settings so Devanagari renders at
the same size and weight. Set the Devanagari font if the profile or client names
one (common: Nirmala UI, Mangal, Kokila, Kohinoor Devanagari, Noto Sans Devanagari).

Tell the translator, when relevant:
- The table of contents and index are Word fields: update them in Word (right-click → Update
  Field) after opening; page numbers will shift because Marathi runs longer or shorter.
- Tracked changes in the source: extraction skips deleted text; ask the translator to accept
  or reject changes first for a clean source.
- Text inside images, charts and SmartArt is not editable text; list each one with its page
  so the translator can arrange new artwork or add a caption.

Batching: translate 30–60 segments per batch, in document order, so context carries. For
books and long reports, work chapter by chapter / section by section, running mechanical QA
after each part.

## Other formats

| Source | Route |
|---|---|
| **.doc / .rtf / .odt** | Convert to .docx first (in Word or LibreOffice), then use the Word route; deliver .docx and say so. |
| **PDF with selectable text** | Extract text in reading order (see the pdf-reading skill if available). Rebuild as .docx mirroring headings, paragraphs, lists, tables, page breaks, headers/footers and footnotes as closely as practical. Say plainly that a PDF cannot be edited in place and what differs (fonts, exact line breaks). If the translator has the original Word file, ask for it – it gives a far better result. |
| **Scanned PDF / image** | OCR first; mark low-confidence words `[?]`; never guess illegible text – write `[अवाचनीय]` (or the profile's marker). Seals, stamps, signatures and handwriting become bracketed notes per the profile, e.g. `[शिक्का]`, `[स्वाक्षरी]`, `[हस्तलिखित: …]`. |
| **.pptx** | Translate text frames, tables and notes in place (keep runs and formatting as in the Word route); flag overflow where Marathi is longer. |
| **.xlsx** | Translate only text cells; never touch formulas, numbers, dates or sheet names referenced by formulas. Keep column widths; flag wrapped cells. |
| **Markdown / HTML / XML / DITA** | Translate text nodes only; keep tags, attributes (except human-readable `alt`, `title`), code blocks, inline code, links, anchors and front matter keys. |
| **JSON / YAML / .po / .strings / XLIFF** | Translate values only; keep keys, placeholders (`{0}`, `%s`, `{{name}}`, numbered ones such as a percent sign, number and dollar sign before `s`), escape sequences and markup. Check length limits if given. |
| **Plain text** | Keep line and paragraph breaks unless the profile allows restructuring. |

## File naming

Deliver as `<original name> (मराठी).<ext>` unless the translator or client uses another
convention (record it in the profile). Keep only letters, digits, spaces, `. _ -` and that
final bracketed word in file names.
