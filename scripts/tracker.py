#!/usr/bin/env python3
"""Keep my/JobTracker.xlsx up to date. The tracker is yours: add columns or sheets freely,
this script only looks columns up by their header text on row 3.

USAGE
    python3 scripts/tracker.py created --company "Acme" --title "Head of Analytics" --file X.docx
    python3 scripts/tracker.py status  --company "Acme" --title "Head of Analytics" --status Applied
    python3 scripts/tracker.py add     --company "Acme" --title "Head of Analytics" --link URL
    add --my PATH to use a personal folder other than my/
"""
import argparse
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

SHEET, HEADER_ROW = "Job Applications", 3


def open_tracker(my):
    import openpyxl
    path = os.path.join(my, "JobTracker.xlsx")
    if not os.path.exists(path):
        sys.exit("No tracker at %s. Setup copies templates/JobTracker.xlsx there." % path)
    wb = openpyxl.load_workbook(path)
    ws = wb[SHEET] if SHEET in wb.sheetnames else wb.worksheets[0]
    cols = {}
    for c in range(1, ws.max_column + 1):
        v = ws.cell(HEADER_ROW, c).value
        if v:
            cols[" ".join(str(v).split()).lower()] = c
    return path, wb, ws, cols


def col(cols, *names):
    for n in names:
        if n.lower() in cols:
            return cols[n.lower()]
    return None


def find_or_add(ws, cols, company, title):
    cc, tc, nc = col(cols, "company"), col(cols, "role title"), col(cols, "#")
    last = HEADER_ROW
    for r in range(HEADER_ROW + 1, ws.max_row + 1):
        comp = ws.cell(r, cc).value
        if comp:
            last = r
            if str(comp).strip().lower() == company.lower() and \
                    str(ws.cell(r, tc).value or "").strip().lower() == title.lower():
                return r
    r = last + 1
    ws.cell(r, cc).value, ws.cell(r, tc).value = company, title
    if nc:
        ws.cell(r, nc).value = r - HEADER_ROW
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["created", "status", "add"])
    ap.add_argument("--company", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--file")
    ap.add_argument("--status")
    ap.add_argument("--link")
    ap.add_argument("--my")
    a = ap.parse_args()
    path, wb, ws, cols = open_tracker(common.my_dir(a.my))
    r = find_or_add(ws, cols, a.company, a.title)
    today = datetime.date.today().isoformat()
    sc = col(cols, "status")
    if a.action == "created":
        for name, val in (("resume created (yes/no)", "Yes"), ("resume created on", today)):
            c = col(cols, name)
            if c:
                ws.cell(r, c).value = val
        nc = col(cols, "notes")
        if nc and a.file:
            old = ws.cell(r, nc).value or ""
            if a.file not in str(old):
                ws.cell(r, nc).value = (str(old) + " | " if old else "") + "resume: " + a.file
        if sc and not ws.cell(r, sc).value:
            ws.cell(r, sc).value = "Saved"
    if a.action == "status" and sc:
        ws.cell(r, sc).value = a.status
        if a.status and a.status.lower() == "applied":
            dc = col(cols, "date applied")
            if dc and not ws.cell(r, dc).value:
                ws.cell(r, dc).value = today
    if a.link:
        lc = col(cols, "jd link")
        if lc:
            ws.cell(r, lc).value = a.link
    ws.cell(2, 1).value = "Last updated: " + today
    wb.save(path)
    print("Tracker row %d updated: %s, %s" % (r, a.company, a.title))


if __name__ == "__main__":
    main()
