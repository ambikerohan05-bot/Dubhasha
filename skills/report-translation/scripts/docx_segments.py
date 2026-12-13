#!/usr/bin/env python3
"""
Dubhasha - layout-preserving segmenter for Word (.docx) files.

Translates a .docx without touching its layout: styles, numbering, tables,
headers/footers, footnotes, text boxes, images and fields stay exactly where
they were. Only the text inside runs is replaced.

Commands
  extract  SOURCE.docx SEGMENTS.json
      Write every translatable paragraph as a segment:
        {"id": "d0:p12", "loc": "body", "style": "Heading 1",
         "source": "...", "target": ""}
      Mixed formatting inside a paragraph is marked with tags:
        "The <g1>Ministry</g1> said {1} that..."
        <gN>..</gN>  a stretch of text with its own formatting (bold, italic,
                     font, superscript...). Keep every tag exactly once; you may
                     move tags to suit Marathi word order.
        {N}          a protected object (image, field code, footnote mark).
                     Keep it; do not translate or delete it.

  merge    SEGMENTS.json TRANSLATIONS.tsv
      Fill "target" from a UTF-8 file of lines:  id<TAB>translation
      Use \\n inside the translation for a manual line break.

  status   SEGMENTS.json [--next N]
      Count done / empty segments; optionally print the next N empty ones
      as id<TAB>source lines (ready to translate into a TSV).

  apply    SOURCE.docx SEGMENTS.json OUTPUT.docx [--font NAME] [--lang mr-IN]
      Write the translation back into a copy of SOURCE. Empty targets keep the
      source text. Sizes/bold/italic are mirrored to the complex-script
      properties so Devanagari renders at the same size and weight.
      --font NAME sets the Devanagari (complex-script) font, e.g. "Nirmala UI".

  pair     SOURCE.docx TARGET.docx SEGMENTS.json
      Build source/target segments from an existing translation whose
      paragraph structure matches the source (for QA of a finished file).

  text     FILE.docx
      Print plain paragraph text (one per line) - used by other scripts.

Requires python-docx (pip install python-docx).
"""
import json
import re
import sys
import copy

try:
    import docx
    from docx.oxml.ns import qn
except ImportError:
    sys.exit("python-docx is missing: pip install python-docx "
             "(add --break-system-packages if pip asks)")

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
MC_FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"
PROTECTED_CHILDREN = {
    qn("w:drawing"), qn("w:pict"), qn("w:object"), qn("w:fldChar"),
    qn("w:instrText"), qn("w:footnoteReference"), qn("w:endnoteReference"),
    qn("w:commentReference"), qn("w:sym"), qn("w:ruby"),
    "{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent",
}
TEXT_CHILDREN = {qn("w:t"), qn("w:tab"), qn("w:br"), qn("w:cr"),
                 qn("w:noBreakHyphen"), qn("w:softHyphen"),
                 qn("w:lastRenderedPageBreak"), qn("w:rPr")}
TAG_RE = re.compile(r"<g(\d+)>(.*?)</g\1>", re.S)
PH_RE = re.compile(r"\{(\d+)\}")

PART_RELTYPES = (
    "/header", "/footer", "/footnotes", "/endnotes",
)


# ----------------------------------------------------------------- parts
def iter_parts(document):
    """Main document part first, then headers, footers, footnotes, endnotes."""
    main = document.part
    yield "body", main
    seen = {id(main)}
    for rel in main.rels.values():
        if rel.is_external:
            continue
        if not any(rel.reltype.endswith(s) for s in PART_RELTYPES):
            continue
        part = rel.target_part
        if id(part) in seen:
            continue
        seen.add(id(part))
        kind = rel.reltype.rsplit("/", 1)[-1]
        yield kind, part


def part_root(part):
    el = getattr(part, "element", None)
    if el is None:
        el = getattr(part, "_element", None)
    if el is None:
        from docx.oxml.parser import parse_xml
        el = parse_xml(part.blob)
        part._dubhasha_el = el
    return el


# ----------------------------------------------------------------- runs
def nearest_p(el):
    for anc in el.iterancestors():
        if anc.tag == qn("w:p"):
            return anc
    return None


def in_deleted(el, p):
    for anc in el.iterancestors():
        if anc is p:
            return False
        if anc.tag in (qn("w:del"), qn("w:moveFrom")):
            return True
    return False


def in_fallback(el):
    return any(a.tag == MC_FALLBACK for a in el.iterancestors())


def paragraph_runs(p):
    runs = []
    for r in p.iter(qn("w:r")):
        if nearest_p(r) is not p or in_deleted(r, p):
            continue
        runs.append(r)
    return runs


def is_protected(r):
    return any(child.tag in PROTECTED_CHILDREN or child.tag not in TEXT_CHILDREN
               for child in r)


def run_text(r):
    out = []
    for child in r:
        t = child.tag
        if t == qn("w:t"):
            out.append(child.text or "")
        elif t == qn("w:tab"):
            out.append("\t")
        elif t in (qn("w:br"), qn("w:cr")):
            out.append("\n")
        elif t == qn("w:noBreakHyphen"):
            out.append("‑")
    return "".join(out)


def set_run_text(r, text):
    for child in list(r):
        if child.tag != qn("w:rPr"):
            r.remove(child)
    parts = re.split(r"(\t|\n)", text)
    from docx.oxml import OxmlElement
    for piece in parts:
        if piece == "":
            continue
        if piece == "\t":
            r.append(OxmlElement("w:tab"))
        elif piece == "\n":
            r.append(OxmlElement("w:br"))
        else:
            t = OxmlElement("w:t")
            t.text = piece
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            r.append(t)


def signature(r):
    rpr = r.find(qn("w:rPr"))
    if rpr is None:
        sig = ""
    else:
        c = copy.deepcopy(rpr)
        for el in c.iter():
            for a in list(el.attrib):
                if "rsid" in a:
                    del el.attrib[a]
        from lxml import etree
        sig = etree.tostring(c)
    return (sig, id(r.getparent()))


def build_units(p):
    """Return list of units: ('g', [runs]) text groups or ('x', run) protected."""
    units = []
    for r in paragraph_runs(p):
        if is_protected(r):
            units.append(["x", r])
            continue
        txt = run_text(r)
        if units and units[-1][0] == "g":
            last = units[-1][1]
            if signature(last[0]) == signature(r):
                last.append(r)
                continue
            if txt.strip() == "" and last[0].getparent() is r.getparent():
                last.append(r)   # absorb whitespace-only run
                continue
        units.append(["g", [r]])
    # drop empty text groups
    return [u for u in units if u[0] == "x" or
            "".join(run_text(r) for r in u[1]) != ""]


def encode(units):
    groups = [u for u in units if u[0] == "g"]
    protected = [u for u in units if u[0] == "x"]
    if len(groups) <= 1 and not protected:
        return "".join(run_text(r) for r in groups[0][1]) if groups else ""
    out, gi, xi = [], 0, 0
    for u in units:
        if u[0] == "g":
            gi += 1
            out.append("<g%d>%s</g%d>" % (gi, "".join(run_text(r) for r in u[1]), gi))
        else:
            xi += 1
            out.append("{%d}" % xi)
    return "".join(out)


def iter_paragraphs(document):
    for pi, (kind, part) in enumerate(iter_parts(document)):
        root = part_root(part)
        n = 0
        for p in root.iter(qn("w:p")):
            yield "d%d:p%d" % (pi, n), kind, p
            n += 1


def style_name(p, document):
    ppr = p.find(qn("w:pPr"))
    if ppr is None:
        return ""
    ps = ppr.find(qn("w:pStyle"))
    if ps is None:
        return ""
    sid = ps.get(qn("w:val"))
    try:
        for s in document.styles:
            if s.style_id == sid:
                return s.name
    except Exception:
        pass
    return sid or ""


def has_letters(s):
    return re.search(r"[A-Za-zऀ-ॿ]", re.sub(r"<[^>]+>|\{\d+\}", "", s)) is not None


# ----------------------------------------------------------------- commands
def cmd_extract(src, out):
    d = docx.Document(src)
    segs, warn = [], []
    body = part_root(d.part)
    if body.find(".//" + qn("w:ins")) is not None or body.find(".//" + qn("w:del")) is not None:
        warn.append("Document contains tracked changes; deleted text is skipped. "
                    "Accept or reject changes first for a clean result.")
    for sid, kind, p in iter_paragraphs(d):
        units = build_units(p)
        src_text = encode(units)
        if not src_text.strip():
            continue
        seg = {"id": sid, "loc": kind, "style": style_name(p, d),
               "source": src_text, "target": ""}
        if not has_letters(src_text):
            bare = PH_RE.sub("", TAG_RE.sub(lambda m: m.group(2), src_text))
            if not re.search(r"[0-9\u0966-\u096F]", bare):
                continue
            seg["numeric_only"] = True
        if in_fallback(p):
            seg["fallback"] = True
        segs.append(seg)
    data = {"source_file": src, "segment_count": len(segs),
            "warnings": warn, "segments": segs}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    words = sum(len(re.sub(r"<[^>]+>|\{\d+\}", " ", s["source"]).split()) for s in segs)
    print("Extracted %d segments (%d source words) -> %s" % (len(segs), words, out))
    for w in warn:
        print("WARNING:", w)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def cmd_merge(seg_path, tsv_path):
    data = load(seg_path)
    by_id = {s["id"]: s for s in data["segments"]}
    n, unknown = 0, []
    with open(tsv_path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n").rstrip("\r")
            if not line.strip() or "\t" not in line:
                continue
            sid, tgt = line.split("\t", 1)
            sid = sid.strip()
            if sid not in by_id:
                unknown.append(sid)
                continue
            by_id[sid]["target"] = tgt.replace("\\n", "\n").replace("\\t", "\t")
            n += 1
    save(data, seg_path)
    print("Merged %d translations into %s" % (n, seg_path))
    if unknown:
        print("Unknown ids (ignored):", ", ".join(unknown[:20]))


def cmd_status(seg_path, nxt=0):
    data = load(seg_path)
    segs = data["segments"]
    done = [s for s in segs if s.get("target", "").strip()]
    print("Segments: %d | translated: %d | remaining: %d"
          % (len(segs), len(done), len(segs) - len(done)))
    if nxt:
        shown = 0
        for s in segs:
            if not s.get("target", "").strip():
                print("%s\t%s" % (s["id"], s["source"].replace("\n", "\\n")))
                shown += 1
                if shown >= nxt:
                    break


def parse_target(tgt):
    """Return ordered tokens: ('g', n, text) / ('x', n) / ('t', text)."""
    tokens, pos = [], 0
    pattern = re.compile(r"<g(\d+)>(.*?)</g\1>|\{(\d+)\}", re.S)
    for m in pattern.finditer(tgt):
        if m.start() > pos:
            tokens.append(("t", tgt[pos:m.start()]))
        if m.group(1):
            tokens.append(("g", int(m.group(1)), m.group(2)))
        else:
            tokens.append(("x", int(m.group(3))))
        pos = m.end()
    if pos < len(tgt):
        tokens.append(("t", tgt[pos:]))
    return tokens


def mirror_cs(r, font=None, lang=None):
    from docx.oxml import OxmlElement
    rpr = r.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        r.insert(0, rpr)
    pairs = (("w:sz", "w:szCs"), ("w:b", "w:bCs"), ("w:i", "w:iCs"))
    for a, b in pairs:
        ea = rpr.find(qn(a))
        if ea is not None and rpr.find(qn(b)) is None:
            eb = OxmlElement(b)
            for k, v in ea.attrib.items():
                eb.set(k, v)
            ea.addnext(eb)
    if font:
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.insert(0, rf)
        rf.set(qn("w:cs"), font)
        if qn("w:cstheme") in rf.attrib:
            del rf.attrib[qn("w:cstheme")]
    if lang:
        lg = rpr.find(qn("w:lang"))
        if lg is None:
            lg = OxmlElement("w:lang")
            rpr.append(lg)
        lg.set(qn("w:bidi"), lang)


def apply_segment(p, units, tgt, font, lang, problems, sid):
    groups = [u for u in units if u[0] == "g"]
    protected = [u for u in units if u[0] == "x"]
    plain = len(groups) <= 1 and not protected
    if plain:
        if not groups:
            return
        runs = groups[0][1]
        clean = TAG_RE.sub(lambda m: m.group(2), tgt)
        set_run_text(runs[0], clean)
        mirror_cs(runs[0], font, lang)
        for r in runs[1:]:
            r.getparent().remove(r)
        return

    tokens = parse_target(tgt)
    texts = {}
    order = []
    pending = ""
    for tok in tokens:
        if tok[0] == "t":
            if order and order[-1][0] == "g":
                texts[order[-1][1]] = texts.get(order[-1][1], "") + tok[1]
            else:
                pending += tok[1]
        elif tok[0] == "g":
            n = tok[1]
            if n in texts:
                problems.append("%s: tag <g%d> used twice; second use merged" % (sid, n))
                texts[n] += tok[2]
                continue
            texts[n] = pending + tok[2]
            pending = ""
            order.append(("g", n))
        else:
            order.append(("x", tok[1]))
    if pending:
        # text with no following tag
        g_after = [o for o in order if o[0] == "g"]
        if g_after:
            texts[g_after[-1][1]] = texts.get(g_after[-1][1], "") + pending
        elif groups:
            texts[1] = pending
            order.insert(0, ("g", 1))

    missing_g = [i for i in range(1, len(groups) + 1) if i not in texts]
    if missing_g:
        problems.append("%s: tags missing in target: %s (their text is cleared)"
                        % (sid, ", ".join("<g%d>" % i for i in missing_g)))
    missing_x = [i for i in range(1, len(protected) + 1)
                 if ("x", i) not in order]
    if missing_x:
        problems.append("%s: placeholders missing in target: %s (objects kept in place)"
                        % (sid, ", ".join("{%d}" % i for i in missing_x)))

    for i, u in enumerate(groups, 1):
        runs = u[1]
        set_run_text(runs[0], texts.get(i, ""))
        mirror_cs(runs[0], font, lang)
        for r in runs[1:]:
            r.getparent().remove(r)

    # reorder if the target order differs and everything is a direct child of p
    src_order = []
    gi = xi = 0
    for u in units:
        if u[0] == "g":
            gi += 1
            src_order.append(("g", gi))
        else:
            xi += 1
            src_order.append(("x", xi))
    tgt_order = [o for o in order if o in src_order]
    for o in src_order:          # anything missing keeps its relative spot at end
        if o not in tgt_order:
            tgt_order.append(o)
    if tgt_order != src_order:
        elems = {}
        gi = xi = 0
        for u in units:
            if u[0] == "g":
                gi += 1
                elems[("g", gi)] = u[1][0]
            else:
                xi += 1
                elems[("x", xi)] = u[1]
        def top(e):
            while e.getparent() is not p:
                e = e.getparent()
                if e is None:
                    return None
            return e
        conts = {k: top(e) for k, e in elems.items()}
        ok = None not in conts.values() and \
            len(set(id(c) for c in conts.values())) == len(conts)
        if ok:
            # each container must hold runs of only its own unit
            for k, c in conts.items():
                if c is elems[k]:
                    continue
                inner = [r for r in c.iter(qn("w:r")) if nearest_p(r) is p]
                if len(inner) != 1 and k[0] == "g":
                    ok = False
        if ok:
            kids = list(p)
            first_idx = min(kids.index(c) for c in conts.values())
            for c in conts.values():
                p.remove(c)
            for k, key in enumerate(tgt_order):
                p.insert(first_idx + k, conts[key])
        else:
            problems.append("%s: tags reordered but the paragraph contains links/"
                            "fields; kept source order - check formatting" % sid)


def cmd_apply(src, seg_path, out, font=None, lang="mr-IN"):
    data = load(seg_path)
    by_id = {s["id"]: s for s in data["segments"]}
    by_source = {}
    for s in data["segments"]:
        if s.get("target", "").strip() and not s.get("fallback"):
            by_source.setdefault(s["source"], s["target"])
    d = docx.Document(src)
    problems, applied, kept = [], 0, 0
    for sid, kind, p in iter_paragraphs(d):
        seg = by_id.get(sid)
        if not seg:
            continue
        tgt = seg.get("target", "")
        if not tgt.strip() and seg.get("fallback"):
            tgt = by_source.get(seg["source"], "")
        if not tgt.strip():
            kept += 1
            continue
        units = build_units(p)
        if encode(units) != seg["source"]:
            problems.append("%s: source text changed since extraction; skipped" % sid)
            continue
        apply_segment(p, units, tgt, font, lang, problems, sid)
        applied += 1
    for kind, part in iter_parts(d):
        if hasattr(part, "_dubhasha_el"):
            from lxml import etree
            part._blob = etree.tostring(part._dubhasha_el, xml_declaration=True,
                                        encoding="UTF-8", standalone=True)
    d.save(out)
    print("Applied %d segments, %d left in source language -> %s" % (applied, kept, out))
    for pr in problems:
        print("CHECK:", pr)


def paragraph_texts(path):
    d = docx.Document(path)
    out = []
    for sid, kind, p in iter_paragraphs(d):
        t = "".join(run_text(r) for r in paragraph_runs(p) if not is_protected(r))
        out.append((sid, kind, t))
    return out


def cmd_pair(src, tgt, out):
    d_src = docx.Document(src)
    s_list = []
    for sid, kind, p in iter_paragraphs(d_src):
        units = build_units(p)
        s_list.append((sid, kind, encode(units), style_name(p, d_src)))
    t_list = paragraph_texts(tgt)
    t_by_id = {sid: t for sid, kind, t in t_list}
    segs = []
    for sid, kind, stext, style in s_list:
        bare = PH_RE.sub("", TAG_RE.sub(lambda m: m.group(2), stext))
        if not bare.strip() or not (has_letters(bare) or
                                    re.search(r"[0-9\u0966-\u096F]", bare)):
            continue
        plain = TAG_RE.sub(lambda m: m.group(2), stext)
        plain = PH_RE.sub("", plain)
        segs.append({"id": sid, "loc": kind, "style": style,
                     "source": plain, "target": t_by_id.get(sid, "")})
    ok = len(s_list) == len(t_list)
    data = {"source_file": src, "target_file": tgt, "segment_count": len(segs),
            "warnings": [] if ok else [
                "Paragraph counts differ (source %d, target %d): pairing by "
                "position is unreliable; align manually." % (len(s_list), len(t_list))],
            "segments": segs}
    save(data, out)
    print("Paired %d segments -> %s" % (len(segs), out))
    for w in data["warnings"]:
        print("WARNING:", w)


def cmd_text(path):
    for sid, kind, t in paragraph_texts(path):
        if t.strip():
            print(t.replace("\n", " "))


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    c = argv[1]
    a = argv[2:]
    opt = {}
    pos = []
    i = 0
    while i < len(a):
        if a[i].startswith("--"):
            opt[a[i][2:]] = a[i + 1] if i + 1 < len(a) else ""
            i += 2
        else:
            pos.append(a[i])
            i += 1
    if c == "extract":
        cmd_extract(pos[0], pos[1])
    elif c == "merge":
        cmd_merge(pos[0], pos[1])
    elif c == "status":
        cmd_status(pos[0], int(opt.get("next", 0) or 0))
    elif c == "apply":
        cmd_apply(pos[0], pos[1], pos[2], opt.get("font"), opt.get("lang", "mr-IN"))
    elif c == "pair":
        cmd_pair(pos[0], pos[1], pos[2])
    elif c == "text":
        cmd_text(pos[0])
    else:
        sys.exit("Unknown command %s. Run with --help." % c)


if __name__ == "__main__":
    main(sys.argv)
