#!/usr/bin/env python3
"""
Dubhasha - measure how much the translator changed a Dubhasha draft.

This is the honest accuracy number: the share of the draft the translator
could keep as-is or with a light touch.

Usage
  edit_rate.py DRAFT FINAL [--report REPORT.md]

DRAFT / FINAL: .docx, .txt, .md, or a segments .json (targets are used).

Per paragraph (aligned in order):
  unchanged  similarity 100%
  light      >= 90%   (a word or two, punctuation, spelling)
  moderate   70-90%   (phrasing reworked)
  heavy      < 70%    (rewritten)
  added / removed     paragraph only in one file

Ready-to-use rate = (unchanged + light) / aligned paragraphs.
Character accuracy = overall similarity of draft and final text.
Also lists recurring word substitutions (draft -> final): candidates for the
style profile and glossary. Never apply them without the translator's yes.
"""
import difflib
import json
import os
import re
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def paras(path):
    if path.endswith(".json"):
        d = json.load(open(path, encoding="utf-8"))
        return [re.sub(r"</?g\d+>|\{\d+\}", "", s.get("target", "")).strip()
                for s in d["segments"] if s.get("target", "").strip()]
    if path.endswith(".docx"):
        r = subprocess.run([sys.executable, os.path.join(HERE, "docx_segments.py"), "text", path],
                           capture_output=True, text=True)
        t = r.stdout
    else:
        t = open(path, encoding="utf-8", errors="replace").read()
    return [p.strip() for p in t.splitlines() if p.strip()]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def main(argv):
    if len(argv) < 3 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    draft, final = paras(argv[1]), paras(argv[2])
    report = argv[argv.index("--report") + 1] if "--report" in argv else None
    sm = difflib.SequenceMatcher(a=[norm(x) for x in draft], b=[norm(x) for x in final], autojunk=False)
    pairs, added, removed = [], 0, 0
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "equal":
            pairs += [(draft[a1 + k], final[b1 + k]) for k in range(a2 - a1)]
        elif op == "replace":
            n = min(a2 - a1, b2 - b1)
            pairs += [(draft[a1 + k], final[b1 + k]) for k in range(n)]
            removed += (a2 - a1) - n
            added += (b2 - b1) - n
        elif op == "delete":
            removed += a2 - a1
        elif op == "insert":
            added += b2 - b1
    cls = Counter()
    subs = Counter()
    for d, f in pairs:
        r = difflib.SequenceMatcher(a=norm(d), b=norm(f), autojunk=False).ratio()
        if r == 1.0:
            cls["unchanged"] += 1
        elif r >= 0.9:
            cls["light"] += 1
        elif r >= 0.7:
            cls["moderate"] += 1
        else:
            cls["heavy"] += 1
        if 0.5 <= r < 1.0:
            dw, fw = d.split(), f.split()
            for op, a1, a2, b1, b2 in difflib.SequenceMatcher(a=dw, b=fw, autojunk=False).get_opcodes():
                if op == "replace" and (a2 - a1) <= 3 and (b2 - b1) <= 3:
                    subs[(" ".join(dw[a1:a2]), " ".join(fw[b1:b2]))] += 1
    n = len(pairs) or 1
    ready = cls["unchanged"] + cls["light"]
    char_acc = difflib.SequenceMatcher(a=norm(" ".join(draft)), b=norm(" ".join(final)),
                                       autojunk=False).ratio()
    lines = ["# Dubhasha edit rate", "",
             "Draft: %s" % argv[1], "Final: %s" % argv[2], "",
             "| Measure | Value |", "|---|---|",
             "| Aligned paragraphs | %d |" % len(pairs),
             "| Unchanged | %d |" % cls["unchanged"],
             "| Light edits (>=90%% kept) | %d |" % cls["light"],
             "| Moderate edits (70-90%%) | %d |" % cls["moderate"],
             "| Heavy rewrites (<70%%) | %d |" % cls["heavy"],
             "| Paragraphs added / removed by translator | %d / %d |" % (added, removed),
             "| **Ready-to-use rate** | **%.0f%%** |" % (100 * ready / n),
             "| Character accuracy | %.1f%% |" % (100 * char_acc),
             "", "## Recurring substitutions (draft -> final)", ""]
    common = [(k, v) for k, v in subs.most_common(60)]
    if not common:
        lines.append("None.")
    for (a, b), v in common:
        lines.append("- %s -> %s  (x%d)" % (a, b, v))
    lines += ["", "_Substitutions seen 2+ times are strong candidates for the style profile "
              "or glossary. Ask the translator before recording them._"]
    out = "\n".join(lines)
    if report:
        open(report, "w", encoding="utf-8").write(out + "\n")
    print(out)


if __name__ == "__main__":
    main(sys.argv)
