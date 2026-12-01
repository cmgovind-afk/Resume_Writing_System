#!/usr/bin/env python3
"""First-run setup. Creates your personal folder my/ and checks your computer.

USAGE
    python3 setup.py              create my/ (safe to run again: never overwrites your files)
    python3 setup.py --example    fill my/ with John Doe's sample data to try the system
    python3 setup.py --status     show what is filled in and what is still missing

Your AI runs this for you during the setup interview (playbooks/01_setup.md).
my/ is listed in .gitignore, so nothing personal is ever pushed to GitHub by mistake.
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
MY = os.path.join(ROOT, "my")
KIT = os.path.join(ROOT, "evidence_kit")

BLANK_CONFIG = """{
  "name": "",
  "contact": {"location": "", "phone": "", "email": "", "linkedin": ""},
  "career_start": "",
  "template": "resume_v3.docx",
  "roles": [],
  "leadership_strengths": [],
  "certifications": [],
  "education": [],
  "skills": [],
  "languages": "",
  "availability_note": "",
  "sections": {"leadership_strengths": true, "certifications": true, "education": true,
               "skills": true, "languages": true},
  "checks": {"spelling_default": "US", "banned_words": [], "allow_words": [], "internal_terms": {}}
}
"""
LEARNINGS = """# LEARNINGS.md

Every time you correct the AI ("never call me a guru", "my title at Acme was Lead, not
Head"), it writes the rule here, dated, in one line. The AI reads this file before every
resume and a rule here wins over rules/PREFERENCES.md (never over the non-negotiables
in rules/RULES.md section 1).

"""
PROFILE = """# PROFILE.md

Your answers to persona/PERSONA_QUESTIONS.md. Fill them all at setup, or let the AI ask the
two or three that matter with each new resume. Write facts here, not wishes: anything that
ends up on a resume still needs an entry in EVIDENCE.md.

"""


def check_python():
    ok = sys.version_info >= (3, 9)
    print("%s Python %d.%d (need 3.9 or later)" % ("OK " if ok else "NO ", *sys.version_info[:2]))
    missing = []
    for mod, pkg in (("docx", "python-docx"), ("openpyxl", "openpyxl")):
        try:
            __import__(mod)
            print("OK  %s" % pkg)
        except ImportError:
            print("NO  %s" % pkg)
            missing.append(pkg)
    if missing:
        cmd = [sys.executable, "-m", "pip", "install", "--user"] + missing
        print("\nInstalling: %s" % " ".join(cmd))
        r = subprocess.run(cmd)
        if r.returncode != 0:
            print("Could not install. Run this yourself: %s -m pip install %s"
                  % (sys.executable, " ".join(missing)))
    return ok


def put(path, text=None, src=None):
    if os.path.exists(path):
        print("kept      %s" % os.path.relpath(path, ROOT))
        return
    if src:
        shutil.copy(src, path)
    else:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print("created   %s" % os.path.relpath(path, ROOT))


def create(example=False):
    for d in ("", "sources", "applications"):
        os.makedirs(os.path.join(MY, d), exist_ok=True)
    ex = os.path.join(KIT, "example")
    if example:
        put(os.path.join(MY, "config.json"), src=os.path.join(ex, "config.json"))
        put(os.path.join(MY, "EVIDENCE.md"), src=os.path.join(ex, "EVIDENCE.md"))
    else:
        put(os.path.join(MY, "config.json"), BLANK_CONFIG)
        put(os.path.join(MY, "EVIDENCE.md"), src=os.path.join(KIT, "EVIDENCE_TEMPLATE.md"))
    put(os.path.join(MY, "PROFILE.md"), PROFILE)
    put(os.path.join(MY, "LEARNINGS.md"), LEARNINGS)
    put(os.path.join(MY, "JobTracker.xlsx"), src=os.path.join(ROOT, "templates", "JobTracker.xlsx"))
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_evidence.py")])


def status():
    import json
    cfg_path = os.path.join(MY, "config.json")
    if not os.path.exists(cfg_path):
        print("my/ does not exist yet. Run: python3 setup.py")
        sys.exit(1)
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    todo = []
    if not cfg.get("name"):
        todo.append("your name")
    c = cfg.get("contact", {})
    for key in ("location", "phone", "email"):
        if not c.get(key):
            todo.append("contact %s" % key)
    if not c.get("linkedin"):
        print("Optional: no LinkedIn link yet (contact.linkedin)")
    for r in cfg.get("roles", []):
        for key in ("title", "company", "start"):
            if not r.get(key):
                todo.append("%s for role %s" % (key, r.get("id") or r.get("title") or "?"))
    if not cfg.get("career_start"):
        todo.append("career start month (YYYY-MM)")
    if not cfg.get("roles"):
        todo.append("your roles")
    ev = os.path.join(MY, "evidence.json")
    entries = json.load(open(ev)) if os.path.exists(ev) else {}
    n = sum(1 for e in entries.values() if e.get("status") == "confirmed")
    if n < 5:
        todo.append("confirmed evidence entries (you have %d, aim for 5 or more)" % n)
    if cfg.get("sections", {}).get("leadership_strengths", True) and not cfg.get("leadership_strengths"):
        todo.append("3 to 5 leadership strengths (or switch the section off)")
    srcs = [f for f in os.listdir(os.path.join(MY, "sources")) if not f.startswith(".")]
    if not (cfg.get("education") or cfg.get("certifications")):
        print("Optional: no education or certifications yet")
    if not cfg.get("skills"):
        print("Optional: no skills yet")
    if not os.path.exists(os.path.join(MY, "templates", "resume_v3.docx")):
        todo.append("your personal V3 and V4 masters (python3 scripts/make_masters.py)")
    print("Sources dropped in my/sources: %d" % len(srcs))
    print("Still to do: %s" % (", ".join(todo) if todo else "nothing, ready for a first resume"))
    sys.exit(1 if todo else 0)


def main():
    sys.stdout.reconfigure(line_buffering=True)
    if "--status" in sys.argv:
        status()
        return
    print("Checking your computer")
    check_python()
    print("\nCreating my/ (your personal folder, kept out of git)")
    create(example="--example" in sys.argv)
    print("\nNext: drop old CVs, decks and reports into my/sources, then ask your AI to")
    print("continue the setup interview (playbooks/01_setup.md).")


if __name__ == "__main__":
    main()
