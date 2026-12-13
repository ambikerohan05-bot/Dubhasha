# Preserving the original layout

Deliver the translation in the source's own format with its layout intact. Translate text;
never rebuild a document from scratch when its original file is available.

Scripts live in this skill's `scripts/` folder. Run them with `python3`. If python-docx is
missing: `pip install python-docx --break-system-packages`.

## Word (.docx) – the main route

```
python3 scripts/docx_segments.py extract SOURCE.docx job.segments.json
python3 scripts/docx_segments.py status job.segments.json --next 40   # next batch to translate
#   write translations as id<TAB>Marathi lines into batch-01.tsv
python3 scripts/docx_segments.py merge job.segments.json batch-01.tsv
#   ... repeat until status shows 0 remaining ...
python3 scripts/qa_check.py job.segments.json --glossary dubhasha-glossary.csv \
        --numerals devanagari --report job.qa.md          # settings from the profile
python3 scripts/docx_segments.py apply SOURCE.docx job.segments.json "SOURCE (मराठी).docx" \
        [--font "Nirmala UI"]
```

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
the same size and weight. `--font` sets the Devanagari font if the profile or client names
one (common: Nirmala UI, Mangal, Kokila, Kohinoor Devanagari, Noto Sans Devanagari).

Tell the translator, when relevant:
- The table of contents and index are Word fields: update them in Word (right-click → Update
  Field) after opening; page numbers will shift because Marathi runs longer or shorter.
- Tracked changes in the source: the script skips deleted text; ask the translator to accept
  or reject changes first for a clean source.
- Text inside images, charts and SmartArt is not editable text; list each one with its page
  so the translator can arrange new artwork or add a caption.

Batching: translate 30–60 segments per batch, in document order, so context carries. For
books and long reports, work chapter by chapter / section by section, running qa_check after
each part.

## Other formats

| Source | Route |
|---|---|
| **.doc / .rtf / .odt** | Convert to .docx first (`soffice --headless --convert-to docx FILE`), then use the Word route; deliver .docx and say so. |
| **PDF with selectable text** | Extract text in reading order (see the pdf-reading skill if available). Rebuild as .docx mirroring headings, paragraphs, lists, tables, page breaks, headers/footers and footnotes as closely as practical. Say plainly that a PDF cannot be edited in place and what differs (fonts, exact line breaks). If the translator has the original Word file, ask for it – it gives a far better result. |
| **Scanned PDF / image** | OCR first; mark low-confidence words `[?]`; never guess illegible text – write `[अवाचनीय]` (or the profile's marker). Seals, stamps, signatures and handwriting become bracketed notes per the profile, e.g. `[शिक्का]`, `[स्वाक्षरी]`, `[हस्तलिखित: …]`. |
| **.pptx** | Translate text frames, tables and notes in place with python-pptx (keep runs and formatting as in the Word route); flag overflow where Marathi is longer. |
| **.xlsx** | Translate only text cells; never touch formulas, numbers, dates or sheet names referenced by formulas. Keep column widths; flag wrapped cells. |
| **Markdown / HTML / XML / DITA** | Translate text nodes only; keep tags, attributes (except human-readable `alt`, `title`), code blocks, inline code, links, anchors and front matter keys. |
| **JSON / YAML / .po / .strings / XLIFF** | Translate values only; keep keys, placeholders (`{0}`, `%s`, `{{name}}`, `%1$s`), escape sequences and markup. Check length limits if given. |
| **Plain text** | Keep line and paragraph breaks unless the profile allows restructuring. |

## File naming

Deliver as `<original name> (मराठी).<ext>` unless the translator or client uses another
convention (record it in the profile). Keep only letters, digits, spaces, `. _ -` and that
final bracketed word in file names.
