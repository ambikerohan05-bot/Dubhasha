#!/usr/bin/env python3
"""
Dubhasha - measurable style evidence from a translator's Marathi samples.

Usage
  style_metrics.py SAMPLE1 [SAMPLE2 ...] [--source EN_FILE ...] [--json OUT.json]

SAMPLEs are the translator's own Marathi (.docx, .txt, .md). If --source gives
the matching English originals (same order), parallel ratios are added.

The numbers are evidence for the style profile, not verdicts: a style rule is
written only after the translator confirms it.
"""
import json
import os
import re
import statistics
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

PAIRS = [  # (label, [variant A forms], [variant B forms])
    ("सरकार / शासन", ["सरकार"], ["शासन"]),
    ("कॉम्प्युटर / संगणक", ["कॉम्प्युटर", "कम्प्युटर"], ["संगणक"]),
    ("मोबाईल / भ्रमणध्वनी", ["मोबाईल", "मोबाइल"], ["भ्रमणध्वनी"]),
    ("इंटरनेट / आंतरजाल", ["इंटरनेट"], ["आंतरजाल"]),
    ("टेक्नॉलॉजी / तंत्रज्ञान", ["टेक्नॉलॉजी"], ["तंत्रज्ञान"]),
    ("मीडिया / प्रसारमाध्यम", ["मीडिया", "मिडिया"], ["प्रसारमाध्यम", "माध्यम"]),
    ("बजेट / अर्थसंकल्प", ["बजेट"], ["अर्थसंकल्प"]),
    ("ऑफिस / कार्यालय", ["ऑफिस"], ["कार्यालय"]),
    ("कोर्ट / न्यायालय", ["कोर्ट"], ["न्यायालय"]),
    ("पोलीस / पोलिस", ["पोलीस"], ["पोलिस"]),
    ("मिशन / मोहीम", ["मिशन"], ["मोहीम", "मोहिम"]),
    ("टीम / संघ, चमू", ["टीम"], ["संघ", "चमू"]),
    ("रिपोर्ट / अहवाल", ["रिपोर्ट"], ["अहवाल"]),
    ("प्रॉब्लेम / समस्या", ["प्रॉब्लेम"], ["समस्या"]),
]
NASAL_CONJ = re.compile(r"[ङञणनम]्[कखगघचछजझटठडढतथदधपफबभ]")
ANUSVARA_STOP = re.compile(r"ं[कखगघचछजझटठडढतथदधपफबभ]")


def text_of(path):
    if path.endswith(".docx"):
        r = subprocess.run([sys.executable, os.path.join(HERE, "docx_segments.py"), "text", path],
                           capture_output=True, text=True)
        return r.stdout
    return open(path, encoding="utf-8", errors="replace").read()


def paragraphs(t):
    return [p.strip() for p in re.split(r"\n\s*\n|\n", t) if p.strip()]


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.?!।])\s+|\n+", t) if len(s.strip().split()) >= 2]


def per_k(n, words):
    return round(n * 1000 / max(words, 1), 1)


def analyse(t):
    words = re.findall(r"\S+", t)
    W = len(words)
    sents = sentences(t)
    slen = [len(s.split()) for s in sents] or [0]
    paras = paragraphs(t)
    dev_digits = len(re.findall(r"[०-९]+", t))
    lat_digits = len(re.findall(r"(?<![A-Za-z])[0-9]+", t))
    latin = re.findall(r"\b[A-Za-z][A-Za-z.]*\b", t)
    m = {
        "words": W,
        "sentences": len(sents),
        "avg_sentence_words": round(statistics.mean(slen), 1),
        "median_sentence_words": statistics.median(slen),
        "long_sentences_pct(>25w)": round(100 * sum(1 for x in slen if x > 25) / max(len(slen), 1), 1),
        "paragraphs": len(paras),
        "avg_paragraph_sentences": round(len(sents) / max(len(paras), 1), 1),
        "numerals": {"devanagari_groups": dev_digits, "international_groups": lat_digits},
        "latin_tokens_per_1000w": per_k(len(latin), W),
        "top_latin_tokens": Counter(latin).most_common(15),
        "english_in_brackets": len(re.findall(r"\([^)]*[A-Za-z]{3,}[^)]*\)", t)),
        "hyphens_per_1000w": per_k(len(re.findall(r"(?<=\S)-(?=\S)", t)), W),
        "dashes(— –)": len(re.findall(r"[—–]", t)),
        "quotes": {"curly_double“”": len(re.findall(r"[“”]", t)),
                   "straight_double\"": t.count('"'),
                   "curly_single‘’": len(re.findall(r"[‘’]", t)),
                   "straight_single'": t.count("'")},
        "danda_।": t.count("।"),
        "full_stops": len(re.findall(r"[ऀ-ॿ]\.", t)),
        "eyelash_ra": {"ऱ्य (U+0931)": t.count("ऱ्"),
                       "र्‍य (ZWJ)": t.count("र्‍")},
        "candra_a": {"ॲ (U+0972)": t.count("ॲ"), "अॅ (अ+ॅ)": t.count("अॅ"),
                     "ऑ": t.count("ऑ")},
        "nasal_spelling": {"anusvara_before_stop(संबंध)": len(ANUSVARA_STOP.findall(t)),
                           "nasal_conjunct(सम्बन्ध)": len(NASAL_CONJ.findall(t))},
        "passive_करण्यात_आले_per_1000w": per_k(len(re.findall(r"करण्यात\s+(?:आल|येत|येईल|येणार)", t)), W),
        "said_forms": {"म्हणाले (honorific/plural)": t.count("म्हणाले"),
                       "म्हणाला/म्हणाली": t.count("म्हणाला") + t.count("म्हणाली")},
        "word_choices": {},
        "exclamations": t.count("!"),
        "questions": t.count("?"),
    }
    for label, a, b in PAIRS:
        ca = sum(t.count(x) for x in a)
        cb = sum(t.count(x) for x in b)
        if ca or cb:
            m["word_choices"][label] = [ca, cb]
    return m


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    samples, sources, out = [], [], None
    mode = "s"
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--source":
            mode = "e"
        elif a == "--json":
            out = argv[i + 1]
            i += 1
        else:
            (samples if mode == "s" else sources).append(a)
        i += 1
    mr = "\n\n".join(text_of(p) for p in samples)
    res = {"samples": samples, "marathi": analyse(mr)}
    if sources:
        en = "\n\n".join(text_of(p) for p in sources)
        en_s = sentences(en)
        mr_s = sentences(mr)
        res["parallel"] = {
            "english_words": len(en.split()),
            "sentence_ratio_mr_to_en": round(len(mr_s) / max(len(en_s), 1), 2),
            "paragraph_ratio_mr_to_en": round(len(paragraphs(mr)) / max(len(paragraphs(en)), 1), 2),
            "char_ratio_mr_to_en": round(len(mr) / max(len(en), 1), 2),
            "hint": "sentence_ratio > 1.15 suggests the translator splits long English "
                    "sentences; < 0.9 suggests merging; ~1.0 suggests mirroring.",
        }
    s = json.dumps(res, ensure_ascii=False, indent=1)
    if out:
        open(out, "w", encoding="utf-8").write(s)
    print(s)


if __name__ == "__main__":
    main(sys.argv)
