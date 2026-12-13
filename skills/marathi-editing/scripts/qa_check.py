#!/usr/bin/env python3
"""
Dubhasha - mechanical QA for English -> Marathi segments.

Usage
  qa_check.py SEGMENTS.json [--glossary dubhasha-glossary.csv]
              [--numerals devanagari|international|any]
              [--no-hyphens] [--keep-latin "API,GST,PDF"]
              [--report REPORT.md]

SEGMENTS.json is the file made by docx_segments.py (extract or pair), or any
JSON of the form {"segments": [{"id": "...", "source": "...", "target": "..."}]}.

Checks (machine-detectable only - meaning is checked by the reviewer):
  EMPTY        target missing
  UNTRANSLATED target equals source / has no Devanagari while source has words
  TAGS         <gN> tags or {N} placeholders lost, duplicated or invented
  NUMBERS      numbers in source missing or changed in target
               (Devanagari and international digits are compared as equal;
                Indian and international comma grouping are treated as equal)
  NUMERALS     digit style differs from the profile's choice
  LATIN        English words left in the target (acronyms in --keep-latin skipped)
  URL          URLs / e-mail addresses not carried over exactly
  GLOSSARY     an approved glossary term appears in source but its Marathi
               rendering is not found in target (inflection-tolerant)
  CONSISTENCY  identical source segments translated differently
  LENGTH       target unusually short/long for the source (possible omission
               or addition)
  PUNCT        ? ! ( ) quote counts differ; double spaces; hyphens if banned
  SPELLING     mixed Unicode forms of the same letter (eyelash-ra, candra-a)

Exit code 0 always; the report lists issues with segment ids.
"""
import csv
import json
import re
import sys
from collections import defaultdict, Counter

DEV_DIGITS = "०१२३४५६७८९"
TO_ASCII = str.maketrans(DEV_DIGITS, "0123456789")
TAG_ANY = re.compile(r"</?g\d+>|\{\d+\}")
NUM_RE = re.compile(r"(?<![\wऀ-ॿ])[0-9०-९]+(?:[.,][0-9०-९]+)*")
URL_RE = re.compile(r"(?:https?://|www\.)\S+|[\w.+-]+@[\w-]+\.[\w.]+")
LATIN_WORD = re.compile(r"\b[A-Za-z][A-Za-z'’-]*\b")
DEV = re.compile(r"[ऀ-ॿ]")
MATRAS = "ािीुूृेैोौंःँ्"


def strip_tags(s):
    return TAG_ANY.sub("", s or "")


def norm_num(n):
    n = n.translate(TO_ASCII)
    n = n.rstrip(".,")
    if re.fullmatch(r"\d{1,3}(,\d{2,3})+(\.\d+)?", n):
        n = n.replace(",", "")
    return n


def numbers(s):
    out = []
    for m in NUM_RE.finditer(strip_tags(s)):
        n = norm_num(m.group(0))
        if n:
            out.append(n)
    return Counter(out)


def stem(mr):
    w = mr.strip()
    # drop one final vowel sign / anusvara so inflected forms still match
    while len(w) > 2 and w[-1] in MATRAS:
        w = w[:-1]
        break
    return w


def load_glossary(path):
    terms = []
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            en = (row.get("english") or "").strip()
            mr = (row.get("marathi") or "").strip()
            st = (row.get("status") or "approved").strip().lower()
            if en and mr and st in ("approved", "client", "locked"):
                terms.append((en, mr))
    terms.sort(key=lambda t: -len(t[0]))
    return terms


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    opts = {"numerals": "any"}
    flags = set()
    pos = []
    a = argv[1:]
    i = 0
    while i < len(a):
        if a[i] in ("--no-hyphens",):
            flags.add(a[i][2:])
            i += 1
        elif a[i].startswith("--"):
            opts[a[i][2:]] = a[i + 1]
            i += 2
        else:
            pos.append(a[i])
            i += 1
    data = json.load(open(pos[0], encoding="utf-8"))
    segs = data["segments"]
    keep_latin = set(x.strip().lower() for x in opts.get("keep-latin", "").split(",") if x.strip())
    gloss = load_glossary(opts["glossary"]) if opts.get("glossary") else []

    issues = []   # (id, code, detail)

    def add(sid, code, detail):
        issues.append((sid, code, detail))

    by_src = defaultdict(set)
    total_words = 0
    for s in segs:
        sid, src, tgt = s["id"], s.get("source", ""), s.get("target", "")
        ps, pt = strip_tags(src), strip_tags(tgt)
        total_words += len(ps.split())
        if not pt.strip():
            add(sid, "EMPTY", "no translation")
            continue
        if pt.strip() == ps.strip() and re.search(r"[A-Za-z]{3,}", ps):
            add(sid, "UNTRANSLATED", "target identical to source")
        elif re.search(r"[A-Za-z]{3,}", ps) and not DEV.search(pt):
            add(sid, "UNTRANSLATED", "no Devanagari in target")

        # tags
        st = Counter(re.findall(r"</?g\d+>|\{\d+\}", src))
        tt = Counter(re.findall(r"</?g\d+>|\{\d+\}", tgt))
        if st != tt:
            lost = list((st - tt).elements())
            extra = list((tt - st).elements())
            add(sid, "TAGS", "lost %s; extra %s" % (lost or "-", extra or "-"))

        # numbers
        ns, nt = numbers(src), numbers(tgt)
        if ns != nt:
            miss = list((ns - nt).elements())
            extra = list((nt - ns).elements())
            if miss or extra:
                add(sid, "NUMBERS", "missing %s; extra %s" % (miss or "-", extra or "-"))
        if opts["numerals"] == "devanagari" and re.search(r"[0-9]", re.sub(r"[A-Za-z]+[0-9]+|[0-9]+[A-Za-z]+", "", pt)):
            add(sid, "NUMERALS", "international digits in target; profile uses Devanagari")
        if opts["numerals"] == "international" and re.search(r"[०-९]", pt):
            add(sid, "NUMERALS", "Devanagari digits in target; profile uses international")

        # URLs / emails
        for u in URL_RE.findall(ps):
            if u.rstrip(".,;)") not in pt:
                add(sid, "URL", "not carried over exactly: %s" % u)

        # Latin leftovers
        left = []
        for w in LATIN_WORD.findall(URL_RE.sub("", pt)):
            if w.lower() in keep_latin:
                continue
            left.append(w)
        if left and DEV.search(pt):
            add(sid, "LATIN", "English left in target: %s" % ", ".join(sorted(set(left))[:12]))

        # glossary
        low = " " + re.sub(r"\s+", " ", ps.lower()) + " "
        for en, mr in gloss:
            if re.search(r"(?<![a-z])" + re.escape(en.lower()) + r"(?![a-z])", low):
                variants = [v.strip() for v in re.split(r"[;/|]", mr) if v.strip()]
                if not any(stem(v) in pt for v in variants):
                    add(sid, "GLOSSARY", "'%s' -> expected '%s'" % (en, mr))

        # length
        if len(ps) >= 40:
            ratio = len(pt) / max(len(ps), 1)
            if ratio < 0.5:
                add(sid, "LENGTH", "target is %.0f%% of source length - possible omission" % (ratio * 100))
            elif ratio > 2.0:
                add(sid, "LENGTH", "target is %.0f%% of source length - possible addition" % (ratio * 100))

        # punctuation
        for ch in "?!()":
            if ps.count(ch) != pt.count(ch):
                add(sid, "PUNCT", "count of '%s' differs (%d vs %d)" % (ch, ps.count(ch), pt.count(ch)))
        q_s = len(re.findall(r"[\"“”]", ps))
        q_t = len(re.findall(r"[\"“”]", pt))
        if q_s != q_t:
            add(sid, "PUNCT", "double-quote count differs (%d vs %d)" % (q_s, q_t))
        if "  " in pt:
            add(sid, "PUNCT", "double space")
        if "no-hyphens" in flags and re.search(r"[ऀ-ॿ]-|-[ऀ-ॿ]", pt):
            add(sid, "PUNCT", "hyphen used; profile avoids hyphens")
        if "।" in pt and "." in pt:
            add(sid, "PUNCT", "both danda (।) and full stop used")

        # mixed Unicode forms
        if "ऱ्" in pt and "र्‍" in pt:
            add(sid, "SPELLING", "eyelash-ra typed two ways (ऱ्य and र्‍य) in one segment")
        by_src[ps.strip()].add(pt.strip())

    # corpus-level unicode consistency
    alltgt = " ".join(strip_tags(s.get("target", "")) for s in segs)
    if "ऱ्" in alltgt and "र्‍" in alltgt:
        add("ALL", "SPELLING", "eyelash-ra typed two ways across the file (ऱ्य vs र्‍य) - choose one")
    if "ॲ" in alltgt and "अॅ" in alltgt:
        add("ALL", "SPELLING", "candra-a typed two ways across the file (ॲ vs अॅ) - choose one")

    for src, tgts in by_src.items():
        if len(tgts) > 1 and len(src) > 3:
            ids = [s["id"] for s in segs if strip_tags(s.get("source", "")).strip() == src]
            add(",".join(ids[:5]), "CONSISTENCY", "same source translated %d ways: %s" % (len(tgts), src[:60]))

    # report
    counts = Counter(c for _, c, _ in issues)
    flagged = len(set(i for i, c, _ in issues if i != "ALL" and "," not in i))
    lines = ["# Dubhasha mechanical QA",
             "",
             "File: %s" % data.get("source_file", pos[0]),
             "Segments: %d | Source words: %d | Segments with mechanical flags: %d"
             % (len(segs), total_words, flagged),
             "",
             "| Check | Count |", "|---|---|"]
    for code in ["EMPTY", "UNTRANSLATED", "TAGS", "NUMBERS", "NUMERALS", "URL", "LATIN",
                 "GLOSSARY", "CONSISTENCY", "LENGTH", "PUNCT", "SPELLING"]:
        lines.append("| %s | %d |" % (code, counts.get(code, 0)))
    lines += ["", "## Issues", ""]
    if not issues:
        lines.append("No mechanical issues found.")
    for sid, code, detail in issues:
        lines.append("- `%s` **%s** - %s" % (sid, code, detail))
    lines += ["", "_Mechanical checks only. Meaning, register and style are judged in the "
              "review pass (see accuracy-scorecard)._"]
    out = "\n".join(lines)
    if opts.get("report"):
        open(opts["report"], "w", encoding="utf-8").write(out + "\n")
        print("Report written to %s" % opts["report"])
    print(out if len(out) < 6000 else out[:6000] + "\n... (see report file for the rest)")


if __name__ == "__main__":
    main(sys.argv)
