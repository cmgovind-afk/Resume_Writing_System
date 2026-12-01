#!/usr/bin/env python3
"""Check and build a cover letter. Rules: rules/COVER_LETTER.md.

USAGE
    python3 scripts/cover_letter.py check my/applications/Acme/letter.json
    python3 scripts/cover_letter.py build my/applications/Acme/letter.json
    add --my PATH to use a personal folder other than my/

letter.json:
{
  "company": "Acme", "jd_title": "Head of Analytics",
  "contact": "Jane Smith",              # optional; otherwise "Hiring Team"
  "date": "1 December 2026",            # optional; today by default
  "spelling": "US",                     # same as the resume
  "resume_content": "content_HeadOfAnalytics.json",   # for the overlap check
  "headline": "...", "p1": "...", "p2": "...", "p3": "...", "p4": "..."
}
"build" runs "check" first and stops on any BLOCK.
"""
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import validate as v  # noqa: E402


def check(path, my):
    cfg = common.load_config(my)
    L = common.load_json(path)
    base = os.path.dirname(os.path.abspath(path))
    body = " ".join(L.get(k, "") for k in ("p1", "p2", "p3", "p4"))
    n = common.wc(body)
    v.block(n <= 400, "letter body at most 400 words", "%d words" % n)
    for k in ("headline", "p1", "p2", "p3", "p4"):
        v.block(bool(L.get(k, "").strip()), "letter has %s" % k, "missing")
    p1 = L.get("p1", "")
    v.block(L.get("jd_title", "") in p1 and L.get("company", "") in p1,
            "first paragraph names the exact title and the company", "say both in the opening sentence")
    v.warn(bool(re.search(r"look forward to hearing from you", L.get("p4", ""), re.I)),
           "courteous close", "end with thanks and 'I look forward to hearing from you.'")
    v.block(not re.search(r"\b(At|In) [A-Z][\w.&-]+,? I\b", body), "sentences open on 'I' and the verb",
            "write 'I led X at Acme', never 'At Acme, I led X'")
    ctx = v.Ctx(cfg, (L.get("spelling") or cfg["checks"].get("spelling_default", "US")).upper(),
                L.get("allow_spelling", []))
    for k in ("headline", "p1", "p2", "p3", "p4"):
        v.check_text(ctx, "letter %s" % k, L.get(k, ""))
        if k != "headline":
            v.check_sentences("letter %s" % k, L.get(k, ""))
    years = common.career_years(cfg.get("career_start"))
    anchor = {str(years)} if years else set()
    nums = [t for t in re.findall(r"\d+(?:[.,]\d+)*", body)]
    dup = sorted({x for x in nums if nums.count(x) > 1} - anchor)
    v.block(not dup, "no number repeated inside the letter", "%s" % dup)
    rc = L.get("resume_content")
    if rc:
        rp = rc if os.path.isabs(rc) else os.path.join(base, rc)
        if os.path.exists(rp):
            R = common.load_json(rp)
            rtext = " ".join([R.get("pitch", {}).get("text", ""), R.get("motivation", {}).get("text", "")]
                             + R.get("capabilities", [])
                             + [b.get("text", "") for bl in R.get("bullets", {}).values() for b in bl])
            shared = (common.numeric_tokens(body) & common.numeric_tokens(rtext)) - anchor
            v.block(not shared, "letter numbers differ from the resume",
                    "%s also on the resume; the letter proves fit, the resume proves scale" % sorted(shared))
        else:
            v.warn(False, "resume content for the overlap check", "not found: %s" % rp)
    else:
        v.warn(False, "resume content for the overlap check", "add \"resume_content\" to letter.json")


def build(path, my):
    from docx import Document
    import generate as g
    cfg = common.load_config(my)
    L = common.load_json(path)
    doc = Document(os.path.join(common.ROOT, "templates", "cover_letter.docx"))
    vals = {
        "[Company]": L["company"],
        "Att. [Contact or Hiring Team]": "Att. " + (L.get("contact") or "Hiring Team"),
        "[Date]": L.get("date") or datetime.date.today().strftime("%d %B %Y").lstrip("0"),
        "[Headline: identity as your new JD title]": L["headline"],
        "Dear [First name or Hiring Team],": "Dear %s," % ((L.get("contact") or "").split()[0]
                                                           if L.get("contact") else "Hiring Team"),
        "[P1 INTRODUCTION]": L["p1"], "[P2 LATEST ROLE AND ALIGNED SKILLS]": L["p2"],
        "[P3 EARLIER ROLES AND REMAINING SKILLS]": L["p3"], "[P4 COMPANY AND CLOSE]": L["p4"],
    }
    for p in doc.paragraphs:
        t = p.text.strip()
        if t in vals:
            g.sr(p, vals[t])
        elif t.startswith("Best regards"):
            c = cfg["contact"]
            line = " | ".join(x for x in (c.get("phone"), c.get("email")) if x)
            g.sr(p, "Best regards,\n%s\n%s" % (cfg["name"], line))
    cp = doc.core_properties
    cp.author = cp.last_modified_by = cfg["name"]
    outdir = common.application_dir(my, L["company"])
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "%s_%s_%s_CoverLetter.docx" % (cfg["file_prefix"], common.slug(L["company"]),
                                                             common.slug(L["jd_title"])))
    doc.save(out)
    full = "\n".join(p.text for p in doc.paragraphs)
    left = [m for m in re.findall(r"\[[A-Z][^\]]{2,}\]", full)]
    v.block(not left, "no placeholder left in the letter", "%s" % left)
    if cfg.get("name") != "John Doe":
        for s in v.SAMPLE_MARKERS:
            v.block(s not in full, "no sample (John Doe) content", s)
    print("Saved: %s" % out)


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("check", "build"):
        print(__doc__)
        sys.exit(2)
    my = common.my_dir(a[a.index("--my") + 1] if "--my" in a else None)
    check(a[1], my)
    fails = [r for r in v.results if r[0] == "BLOCK"]
    if a[0] == "build" and not fails:
        build(a[1], my)
        fails = [r for r in v.results if r[0] == "BLOCK"]
    for s, label, d in v.results:
        if s != "PASS":
            print("%-5s | %s%s" % (s, label, (" - " + d) if d else ""))
    print("\ncover letter: %d BLOCK" % len(fails))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
