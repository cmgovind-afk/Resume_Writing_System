#!/usr/bin/env python3
"""Build YOUR personal V3 and V4 master templates in my/templates/.

USAGE
    python3 scripts/make_masters.py [--my PATH]

Takes the John Doe layouts in templates/ and writes your name, contact line (with a working
LinkedIn link), roles, education, certifications, skills, languages, leadership strengths and
availability line from my/config.json.

The parts that change for every job (title, pitch, motivation, competencies, bullets) come from
my/master_content.json if it exists: a general version of your resume, usually built from the
resume you uploaded at setup. Without it, those parts show clear placeholders.

From then on generate.py uses your masters. Change the LOOK in your masters (fonts, colors,
spacing) and the FACTS in my/config.json. Run this again whenever config.json changes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import generate  # noqa: E402
from docx import Document  # noqa: E402

PLACEHOLDER = {
    "jd_title": "[Job title, copied from each job ad]",
    "pitch": {"text": "[Pitch: who you are, written fresh for each job ad]", "evidence": []},
    "motivation": {"text": "[Motivation: what you would do in this job, written for each job ad]",
                   "evidence": []},
    "capabilities": ["[Competency %d]" % i for i in range(1, 10)],
}


def main():
    a = sys.argv[1:]
    my = common.my_dir(a[a.index("--my") + 1] if "--my" in a else None)
    cfg = common.load_config(my)
    for n in common.NOTES:
        print("NOTE  %s" % n)
    if not cfg.get("name") or not cfg.get("roles"):
        sys.exit("my/config.json needs at least your name and your roles first.")
    src = os.path.join(my, "master_content.json")
    if os.path.exists(src):
        c = common.load_json(src)
        c.setdefault("jd_title", PLACEHOLDER["jd_title"])
        print("Using my/master_content.json for the summary, competencies and bullets.")
    else:
        c = dict(PLACEHOLDER)
        c["bullets"] = {r["id"]: [{"text": "[Your strongest result as %s, chosen for each job ad]" % r["title"]}]
                        for r in cfg["roles"]}
        print("No my/master_content.json yet: the summary, competencies and bullets are placeholders.")
    out_dir = os.path.join(my, "templates")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("resume_v3.docx", "resume_v4.docx"):
        doc = Document(os.path.join(common.ROOT, "templates", name))
        generate.build(doc, c, cfg)
        out = os.path.join(out_dir, name)
        doc.save(out)
        print("Saved: %s" % out)
    print("Open them in Word to check your details. Generated resumes now start from these masters.")


if __name__ == "__main__":
    main()
