#!/usr/bin/env python3
"""Build my/evidence.json from my/EVIDENCE.md.

Nobody writes JSON by hand. You (or your AI) edit EVIDENCE.md, then run:

    python3 scripts/build_evidence.py            # uses my/
    python3 scripts/build_evidence.py --my PATH  # another personal folder

An entry in EVIDENCE.md looks like this:

    ### FORECAST-12
    - Claim: Cut monthly forecast preparation from 5 days to 2
    - My part: Designed the model; a team of 3 analysts built it
    - Scope: 4 regions, 120 product lines
    - Source: Q3 2024 operations review deck
    - Status: confirmed

Only entries whose Status says "confirmed" can be cited on a resume. Everything else is
kept in the JSON with its status and the validator refuses to let a resume cite it.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

ID_RE = re.compile(r"^#{2,4}\s+([A-Z0-9][A-Z0-9_\-]{1,40})\s*$")
FIELD_RE = re.compile(r"^\s*[-*]\s*([A-Za-z][A-Za-z /]{0,30}):\s*(.*)$")


def parse(text):
    entries, current, last_key = {}, None, None
    for line in text.splitlines():
        m = ID_RE.match(line.strip())
        if m:
            current = {"fields": {}}
            entries[m.group(1)] = current
            last_key = None
            continue
        if current is None:
            continue
        if line.startswith("#"):
            current, last_key = None, None
            continue
        f = FIELD_RE.match(line)
        if f:
            last_key = f.group(1).strip().lower()
            current["fields"][last_key] = f.group(2).strip()
        elif last_key and line.strip() and not line.strip().startswith("-"):
            current["fields"][last_key] += " " + line.strip()
    out = {}
    for eid, e in entries.items():
        fields = e["fields"]
        status = fields.get("status", "").lower()
        confirmed = "confirm" in status and "need" not in status and "not" not in status
        # Every field except source and verb lists counts as text a number can come from.
        text_parts = [v for k, v in fields.items()
                      if k not in ("source", "status", "allowed", "allowed verbs",
                                   "not allowed", "banned")]
        out[eid] = {
            "claim": fields.get("claim", ""),
            "text": " ".join(text_parts),
            "status": "confirmed" if confirmed else (status or "unconfirmed"),
            "allowed": fields.get("allowed verbs", fields.get("allowed", "")),
            "not_allowed": fields.get("not allowed", ""),
        }
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--my", help="personal folder (default: my/)")
    a = ap.parse_args()
    my = common.my_dir(a.my)
    src = os.path.join(my, "EVIDENCE.md")
    if not os.path.exists(src):
        sys.exit("No %s yet. Setup creates it from evidence_kit/EVIDENCE_TEMPLATE.md." % src)
    with open(src, encoding="utf-8") as f:
        ev = parse(f.read())
    with open(os.path.join(my, "evidence.json"), "w", encoding="utf-8") as f:
        json.dump(ev, f, indent=2, ensure_ascii=False)
    n_ok = sum(1 for e in ev.values() if e["status"] == "confirmed")
    print("evidence.json: %d entries, %d confirmed, %d waiting for confirmation"
          % (len(ev), n_ok, len(ev) - n_ok))
    for eid, e in ev.items():
        if not e["claim"]:
            print("  WARN %s has no 'Claim:' line" % eid)


if __name__ == "__main__":
    main()
