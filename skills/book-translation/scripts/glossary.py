#!/usr/bin/env python3
"""
Dubhasha - project glossary (a UTF-8 CSV the translator owns and can open in Excel).

Columns: english, marathi, domain, status, note, source, added
  status:  approved  - the translator confirmed it; always use it
           client    - mandated by the client/publisher/department; never change
           proposed  - suggested by Dubhasha; use only after the translator approves
           rejected  - do not use (kept so it is not proposed again)
  marathi: several accepted forms may be separated with " / "

Commands
  init    GLOSSARY.csv
  add     GLOSSARY.csv "english" "marathi" [--domain legal] [--status proposed]
                       [--note "..."] [--source "file or person"]
          (updates the row if the English term already exists with the same domain)
  set     GLOSSARY.csv "english" --status approved [--domain legal]
  find    GLOSSARY.csv FILE [--all]
          List glossary terms that occur in FILE (.docx, .txt, .md, or
          segments .json). Use before translating so every hit is applied.
          --all also lists proposed terms.
  check   GLOSSARY.csv
          Report duplicates and conflicts (same English, different approved Marathi).
  show    GLOSSARY.csv [--domain legal] [--status approved]
  export  GLOSSARY.csv OUT.(xlsx|md)
"""
import csv
import datetime
import json
import os
import re
import subprocess
import sys

COLS = ["english", "marathi", "domain", "status", "note", "source", "added"]
HERE = os.path.dirname(os.path.abspath(__file__))


def read(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig") as f:
        return [{c: (r.get(c) or "").strip() for c in COLS} for r in csv.DictReader(f)]


def write(path, rows):
    rows.sort(key=lambda r: (r["domain"].lower(), r["english"].lower()))
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)


def parse(args):
    opts, pos, i = {}, [], 0
    while i < len(args):
        if args[i].startswith("--"):
            key = args[i][2:]
            if i + 1 < len(args) and not args[i + 1].startswith("--"):
                opts[key] = args[i + 1]
                i += 2
            else:
                opts[key] = True
                i += 1
        else:
            pos.append(args[i])
            i += 1
    return opts, pos


def file_text(path):
    if path.endswith(".json"):
        d = json.load(open(path, encoding="utf-8"))
        return "\n".join(s.get("source", "") for s in d.get("segments", []))
    if path.endswith(".docx"):
        out = subprocess.run([sys.executable, os.path.join(HERE, "docx_segments.py"), "text", path],
                             capture_output=True, text=True)
        return out.stdout
    return open(path, encoding="utf-8", errors="replace").read()


def main(argv):
    if len(argv) < 3 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, gpath = argv[1], argv[2]
    opts, pos = parse(argv[3:])
    rows = read(gpath)
    today = datetime.date.today().isoformat()

    if cmd == "init":
        if os.path.exists(gpath):
            print("Glossary already exists: %s (%d terms)" % (gpath, len(rows)))
        else:
            write(gpath, [])
            print("Created %s" % gpath)

    elif cmd == "add":
        en, mr = pos[0], pos[1]
        dom = opts.get("domain", "general")
        for r in rows:
            if r["english"].lower() == en.lower() and r["domain"].lower() == dom.lower():
                if r["status"] == "client" and opts.get("status") != "client":
                    print("Not changed: '%s' is a client-mandated term (%s)" % (en, r["marathi"]))
                    return
                r.update({"marathi": mr, "status": opts.get("status", r["status"] or "proposed"),
                          "note": opts.get("note", r["note"]), "source": opts.get("source", r["source"]),
                          "added": today})
                write(gpath, rows)
                print("Updated: %s -> %s [%s, %s]" % (en, mr, dom, r["status"]))
                return
        rows.append({"english": en, "marathi": mr, "domain": dom,
                     "status": opts.get("status", "proposed"), "note": opts.get("note", ""),
                     "source": opts.get("source", ""), "added": today})
        write(gpath, rows)
        print("Added: %s -> %s [%s, %s]" % (en, mr, dom, opts.get("status", "proposed")))

    elif cmd == "set":
        en = pos[0]
        n = 0
        for r in rows:
            if r["english"].lower() == en.lower() and (not opts.get("domain") or r["domain"] == opts["domain"]):
                r["status"] = opts.get("status", r["status"])
                n += 1
        write(gpath, rows)
        print("Updated %d row(s) for '%s'" % (n, en))

    elif cmd == "find":
        text = " " + re.sub(r"\s+", " ", file_text(pos[0]).lower()) + " "
        wanted = ("approved", "client") + (("proposed",) if opts.get("all") else ())
        hits = []
        for r in sorted(rows, key=lambda r: -len(r["english"])):
            if r["status"] not in wanted:
                continue
            n = len(re.findall(r"(?<![a-z])" + re.escape(r["english"].lower()) + r"(?![a-z])", text))
            if n:
                hits.append((r, n))
        print("%d glossary terms occur in %s" % (len(hits), pos[0]))
        for r, n in hits:
            print("%s\t%s\t[%s, %s]\tx%d%s" % (r["english"], r["marathi"], r["domain"], r["status"], n,
                                                ("\t" + r["note"]) if r["note"] else ""))

    elif cmd == "check":
        seen = {}
        problems = 0
        for r in rows:
            k = r["english"].lower()
            if r["status"] in ("approved", "client"):
                if k in seen and seen[k]["marathi"] != r["marathi"]:
                    problems += 1
                    print("CONFLICT: '%s' -> '%s' [%s] vs '%s' [%s]" % (
                        r["english"], seen[k]["marathi"], seen[k]["domain"], r["marathi"], r["domain"]))
                seen.setdefault(k, r)
            if not r["marathi"]:
                problems += 1
                print("EMPTY: '%s' has no Marathi" % r["english"])
        st = {}
        for r in rows:
            st[r["status"]] = st.get(r["status"], 0) + 1
        print("%d terms %s; %d problems (a conflict across domains may be intended)" % (len(rows), st, problems))

    elif cmd == "show":
        for r in rows:
            if opts.get("domain") and r["domain"] != opts["domain"]:
                continue
            if opts.get("status") and r["status"] != opts["status"]:
                continue
            print("%s\t%s\t[%s, %s]%s" % (r["english"], r["marathi"], r["domain"], r["status"],
                                          ("\t" + r["note"]) if r["note"] else ""))

    elif cmd == "export":
        out = pos[0]
        if out.endswith(".xlsx"):
            from openpyxl import Workbook
            from openpyxl.styles import Font
            wb = Workbook()
            ws = wb.active
            ws.title = "Glossary"
            ws.append([c.capitalize() for c in COLS])
            for c in ws[1]:
                c.font = Font(bold=True)
            for r in rows:
                ws.append([r[c] for c in COLS])
            for col, width in zip("ABCDEFG", (34, 34, 14, 11, 40, 20, 12)):
                ws.column_dimensions[col].width = width
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            wb.save(out)
        else:
            with open(out, "w", encoding="utf-8") as f:
                f.write("| English | मराठी | Domain | Status | Note |\n|---|---|---|---|---|\n")
                for r in rows:
                    f.write("| %s | %s | %s | %s | %s |\n" % (r["english"], r["marathi"], r["domain"],
                                                            r["status"], r["note"]))
        print("Exported %d terms -> %s" % (len(rows), out))
    else:
        sys.exit("Unknown command. Run with --help.")


if __name__ == "__main__":
    main(sys.argv)
