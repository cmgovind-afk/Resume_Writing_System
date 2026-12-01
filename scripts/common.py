"""Shared helpers: folder layout, config loading with defaults, small text utilities.

Every script finds the repo root from its own location. The applicant's personal folder
is <root>/my unless --my points somewhere else (the tests use that).
Works on Python 3.9 and later.
"""
import copy
import datetime
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DEFAULT_CONFIG = {
    "name": "",
    "file_prefix": "",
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
    "sections": {
        "leadership_strengths": True,
        "certifications": True,
        "education": True,
        "skills": True,
        "languages": True,
    },
    "section_titles": {},
    "budgets": {
        "pitch": [80, 120],
        "motivation": [110, 150],
        "overview": [190, 270],
        "document": [740, 920],
        "capabilities_max": 9,
        "capability_chars": 30,
        "capability_words": 8,
        "leadership_max": 5,
        "leadership_words": 24,
    },
    "checks": {
        "spelling_default": "US",
        "no_em_dash": True,
        "no_semicolon": True,
        "no_comma_before_and": True,
        "bullet_comma_cap": 1,
        "years_in_pitch": True,
        "no_headcount_in_summary": True,
        "banned_words": [],
        "allow_words": [],
        "internal_terms": {},
    },
}


DEFAULT_BANNED = ["challenge", "challenges", "challenged", "challenging"]


def default_role_limits(index):
    """Default bullet range and word cap by role position (0 = most recent role)."""
    if index == 0:
        return [3, 6], 24
    if index == 1:
        return [2, 4], 22
    return [1, 3], 20


def _merge(base, extra):
    out = copy.deepcopy(base)
    for k, v in (extra or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out


def my_dir(arg=None):
    return os.path.abspath(arg) if arg else os.path.join(ROOT, "my")


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
KNOWN_KEYS = set(DEFAULT_CONFIG) | {"bullets_per_role"}
NOTES = []


def _date(v):
    """'2021-05' -> 'May 2021', 'present' -> 'Present'. Anything else is kept as written."""
    v = str(v or "").strip()
    m = re.match(r"^(\d{4})-(\d{1,2})$", v)
    if m and 1 <= int(m.group(2)) <= 12:
        return "%s %s" % (MONTHS[int(m.group(2)) - 1], m.group(1))
    if v.lower() in ("present", "now", "current", "today"):
        return "Present"
    return v


def _items(v):
    return ", ".join(str(x) for x in v) if isinstance(v, (list, tuple)) else str(v or "")


def normalize(cfg):
    """Accept the shapes an AI or a person is likely to write, so a guessed format still works."""
    sk = cfg.get("skills")
    if isinstance(sk, dict):
        cfg["skills"] = [{"label": k, "items": _items(v)} for k, v in sk.items()]
    elif isinstance(sk, list):
        out = []
        for s in sk:
            if isinstance(s, dict):
                out.append({"label": s.get("label") or s.get("name") or s.get("group") or "Skills",
                            "items": _items(s.get("items") or s.get("skills") or s.get("tools") or "")})
            else:
                out.append(str(s))
        if out and all(isinstance(s, str) for s in out):
            out = [{"label": "Skills", "items": ", ".join(out)}]
        cfg["skills"] = [s for s in out if isinstance(s, dict)]
    elif isinstance(sk, str) and sk:
        cfg["skills"] = [{"label": "Skills", "items": sk}]
    if isinstance(cfg.get("languages"), (list, tuple)):
        cfg["languages"] = _items(cfg["languages"])
    if isinstance(cfg.get("certifications"), str):
        cfg["certifications"] = [cfg["certifications"]] if cfg["certifications"] else []
    edu = []
    for e in cfg.get("education") or []:
        if isinstance(e, str):
            edu.append({"degree": e, "years": ""})
            continue
        degree = e.get("degree") or e.get("title") or ""
        school = e.get("school") or e.get("institution") or e.get("university") or ""
        if school and school not in degree:
            degree = "%s, %s" % (degree, school) if degree else school
        years = e.get("years") or " - ".join(x for x in (str(e.get("start", "")), str(e.get("end", ""))) if x)
        edu.append({"degree": degree, "years": str(years).replace(" to ", " - ")})
    cfg["education"] = edu
    bpr = cfg.get("bullets_per_role") or {}
    for i, role in enumerate(cfg["roles"]):
        rng, cap = default_role_limits(i)
        role.setdefault("id", "r%d" % (i + 1))
        role.setdefault("bullets", bpr.get(role["id"], rng))
        role.setdefault("max_words", cap)
        role.setdefault("location", "")
        role["start"] = _date(role.get("start", ""))
        role["end"] = _date(role.get("end", "Present")) or "Present"
        for need in ("title", "company"):
            if not role.get(need):
                NOTES.append("role %s has no '%s'" % (role["id"], need))
    for k in set(cfg) - KNOWN_KEYS:
        NOTES.append("unknown key '%s' in config.json is ignored (see evidence_kit/CONFIG_REFERENCE.md)" % k)
    return cfg


def load_config(my):
    path = os.path.join(my, "config.json")
    if not os.path.exists(path):
        raise SystemExit("No my/config.json yet. Run setup first: python3 setup.py, "
                         "or ask your AI to start playbooks/01_setup.md.")
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    cfg = normalize(_merge(DEFAULT_CONFIG, raw))
    # banned_words ADDS to the defaults; allow_words removes a default you do not want.
    ch = cfg["checks"]
    allow = {w.lower() for w in ch.get("allow_words") or []}
    ch["banned_words"] = sorted({w.lower() for w in DEFAULT_BANNED + list(ch.get("banned_words") or [])} - allow)
    if not cfg["file_prefix"]:
        cfg["file_prefix"] = re.sub(r"[^A-Za-z0-9]", "", cfg["name"]) or "Resume"
    return cfg


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def wc(text):
    return len((text or "").split())


def slug(text):
    t = text or ""
    for a, b in (("Æ", "AE"), ("æ", "ae"), ("Ø", "O"), ("ø", "o"), ("Å", "A"), ("å", "a"),
                 ("Ä", "A"), ("ä", "a"), ("Ö", "O"), ("ö", "o"), ("Ü", "U"), ("ü", "u"),
                 ("ß", "ss"), ("é", "e"), ("è", "e")):
        t = t.replace(a, b)
    t = re.sub(r"[^A-Za-z0-9]+", " ", t).strip()
    t = "".join(w[:1].upper() + w[1:] for w in t.split())
    return t or "Untitled"


def career_years(career_start, today=None):
    """Whole years since career_start ("YYYY-MM"). None when not set."""
    m = re.match(r"^(\d{4})-(\d{1,2})", career_start or "")
    if not m:
        return None
    today = today or datetime.date.today()
    months = (today.year - int(m.group(1))) * 12 + (today.month - int(m.group(2)))
    return max(0, months // 12)


def numeric_tokens(text):
    return {t.replace(",", "") for t in re.findall(r"\d+(?:[.,]\d+)*", text or "")}


def section_title(cfg, default):
    return cfg.get("section_titles", {}).get(default, default)


def application_dir(my, company, month=None):
    """my/applications/<Company>. One folder per company."""
    return os.path.join(my, "applications", slug(company))
