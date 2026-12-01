#!/usr/bin/env python3
"""Deterministic quality checks for a resume. Same result whatever AI wrote the text.

USAGE
    python3 scripts/validate.py content my/applications/Acme/content.json [--jd job_ad.txt]
    python3 scripts/validate.py docx my/applications/Acme/JohnDoe_Acme.docx [--title "Exact Title"]
    add --my PATH to use a personal folder other than my/

Exit 0 = every BLOCK check passes. WARN lines are for a human eye only: never loop on them.
The rules behind every check are explained in rules/RULES.md and rules/PREFERENCES.md.
Switches for the preference checks live in my/config.json under "checks".

content.json shape (see evidence_kit/example/content_example.json):
{
  "company": "Acme", "jd_title": "Head of Analytics",
  "spelling": "US",                     # or "UK"; follows the job ad (RULES section 10)
  "jd_file": "job_ad.txt",              # optional, relative to the content.json folder
  "must_haves": ["term", ...],          # the job ad's 3 to 5 must-have terms, verbatim
  "pitch":      {"text": "...", "evidence": ["ID", ...]},
  "motivation": {"text": "...", "evidence": ["ID", ...]},
  "capabilities": ["phrase", ...],
  "leadership_strengths": ["..."],     # optional; config.json holds the standing set
  "availability_note": "...",          # optional; overrides config.json
  "bullets": {"r1": [{"text": "...", "evidence": ["ID"]}], "r2": [...]},
  "allow_spelling": ["Centre of Excellence"]   # proper nouns kept as written
}
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

wc = common.wc
results = []


def block(ok, label, detail=""):
    results.append(("PASS" if ok else "BLOCK", label, "" if ok else detail))


def warn(ok, label, detail=""):
    results.append(("PASS" if ok else "WARN", label, "" if ok else detail))


# ---------------------------------------------------------------- word lists
TIER1 = """spearhead orchestrate champion revolutionize revolutionise catalyze catalyse pioneer
galvanize galvanise synergize synergise ideate conceptualize conceptualise evangelize evangelise
actualize actualise""".split()
PROCESS_VERBS = """draft author compose rewrite proofread summarize summarise paraphrase brainstorm
ideate translate localize localise synthesize synthesise""".split()
TIER2 = """leverage transform elevate harness amplify bolster mobilize mobilise propel foster
cultivate streamline empower unlock position""".split()
HYPE = ["results-driven", "synergy", "thought leader", "passionate", "fast-paced",
        "hard-working", "detail-oriented", "team player", "go-getter", "self-starter",
        "rockstar", "guru", "ninja", "wizard", "visionary", "proven track record"]
SLOP = ["cross-functional collaboration", "drove strategic initiatives",
        "leveraged data to inform decisions", "actionable insights", "innovative solutions",
        "best-in-class", "stakeholder management", "value-add", "move the needle",
        "deep dive", "significant impact", "holistic approach", "dynamic environment",
        "robust ", "seamless "]
IRREGULAR_PAST = set("""led built grew cut drove ran won set made took sold brought began kept spent
taught held gave found oversaw undertook rebuilt saw put bought chose drew fought forecast hit lent
lost met paid rose sent sought spoke stood struck told understood upheld withdrew broke shut wrote
became beat bore did got hung knew laid left let meant read rode sat shot slid sped split spread
stuck swore swam threw wore wove""".split())
PARTICIPLES = """improving reducing increasing enabling driving delivering expanding scaling
cutting lifting boosting generating saving accelerating strengthening shifting embedding
standardizing standardising achieving sustaining flagging powering leading creating building
growing raising lowering streamlining unlocking transforming positioning eliminating""".split()
BANNED_UNICODE = re.compile("[←-⇿✀-➿⬀-⯿✓✔✗✘"
                            "\U0001F000-\U0001FAFF]")
PLACEHOLDERS = ["Job Title Applying For", "[NEEDS CONFIRMATION]", "[SUGGESTED", "[Your strongest",
                "[Pitch:", "[Motivation:", "[Competency", "[Job title"]
SAMPLE_MARKERS = ["John Doe", "john.doe@example.com", "House No 123", "ABC Way",
                  "Northwind", "Contoso", "Fabrikam", "Tailspin", "Example University"]

SELF_DEPRECATION = [
    r"\bi have never\b", r"\bi'?ve never\b", r"\bnever (?:run|led|owned|managed|built|worked)\b",
    r"\bhave not (?:run|worked|led|managed|owned|built|delivered)\b", r"\bhaven'?t\b",
    r"\bno direct experience\b", r"\bno experience (?:in|with|of)\b",
    r"\blimited exposure\b", r"\blimited experience\b", r"\black(?:s|ing)? (?:direct )?experience\b",
    r"\bwhile i have not\b", r"\bwhile i am not\b", r"\bi am not a\b", r"\bi'?m not a\b",
    r"\bmy background is not\b", r"\boutside my (?:domain|experience|background)\b",
    r"\bhave yet to\b", r"\bnot (?:yet )?(?:a|an) (?:expert|specialist)\b"]
PUT_DOWN = [
    r"\bnot just\b", r"\brather than\b", r"\bmore than just\b", r"\binstead of\b", r"\bunlike\b",
    r"\bas opposed to\b", r"\bbeyond (?:just|basic|simple|traditional|mere)\b", r"\bwhere others\b",
    r"\bmost (?:teams|companies|organizations|organisations)\b", r"\bnobody\b",
    r"\bno one (?:reads|opens|uses|looks)\b", r"\bvanity metric", r"\bfeature factor",
    r"\bthe old way\b", r"\blegacy thinking\b", r"\border[- ]tak",
    r"\btraditional (?:bi|reporting|analytics|teams)\b"]
LECTURING = [
    r"\bbefore it is (?:a|an)\b", r"\bbefore being (?:a|an)\b",
    r"\bis not (?:really )?(?:a|an) \w+ problem\b", r"\bnot (?:a|an) \w+ problem,\s*(?:it|but)\b",
    r"\bmore (?:of )?(?:a|an) \w+ problem\b", r"\bless (?:a|an) \w+ problem than\b",
    r"\bthe real (?:problem|challenge|question|issue)\b",
    r"\bwhat (?:you|this|the team|they) (?:need|needs|really need)\b",
    r"\byour (?:real )?(?:problem|challenge|gap|issue)\b",
    r"\b(?:you|they|the team) (?:must|should|need to)\b"]
HEADCOUNT = re.compile(r"\b\d+[- ](?:person|people|member|strong)\b|\bteams? of (?:up to )?\d+"
                       r"|\b\d+\+? (?:product owners|analysts|engineers|developers|direct reports"
                       r"|staff|employees|reports)\b", re.I)
ING_NOUNS = set("""shipping engineering marketing reporting onboarding costing operating consulting
learning tracking training planning during bring building pricing forecasting modeling modelling
processing accounting banking manufacturing sourcing thing something everything morning king string
spring setting meeting funding staffing housing nothing anything""".split())

# ---------------------------------------------------------------- spelling
UK_TO_US = {
    "behaviour": "behavior", "behavioural": "behavioral", "colour": "color", "coloured": "colored",
    "favour": "favor", "favourable": "favorable", "favourite": "favorite", "labour": "labor",
    "honour": "honor", "endeavour": "endeavor", "neighbour": "neighbor", "rumour": "rumor",
    "humour": "humor", "flavour": "flavor", "harbour": "harbor", "defence": "defense",
    "offence": "offense", "licence": "license", "practise": "practice", "practised": "practiced",
    "programme": "program", "programmes": "programs", "catalogue": "catalog",
    "catalogues": "catalogs", "centre": "center", "centres": "centers", "centred": "centered",
    "metre": "meter", "metres": "meters", "litre": "liter", "fibre": "fiber",
    "theatre": "theater", "calibre": "caliber", "manoeuvre": "maneuver", "cheque": "check",
    "enrolment": "enrollment", "fulfilment": "fulfillment", "fulfil": "fulfill",
    "instalment": "installment", "skilful": "skillful", "travelling": "traveling",
    "travelled": "traveled", "traveller": "traveler", "modelling": "modeling",
    "modelled": "modeled", "labelling": "labeling", "labelled": "labeled",
    "cancelling": "canceling", "cancelled": "canceled", "counselling": "counseling",
    "signalling": "signaling", "signalled": "signaled", "fuelled": "fueled",
    "levelled": "leveled", "totalled": "totaled", "judgement": "judgment", "ageing": "aging",
    "grey": "gray", "whilst": "while", "amongst": "among", "amidst": "amid", "learnt": "learned",
    "sceptical": "skeptical", "artefact": "artifact", "artefacts": "artifacts",
    "aluminium": "aluminum", "towards": "toward", "orientated": "oriented"}
# US forms that are wrong in a UK document. Words both variants use (program in
# computing, learned, while, among, toward, check) are left alone on purpose.
US_ONLY = {u: k for k, u in UK_TO_US.items() if u not in (
    "program", "programs", "learned", "while", "among", "amid", "toward", "check", "meter",
    "meters", "license", "practice", "practiced", "oriented", "judgment", "aging")}
ISE_EXEMPT = set("""advise advised advises advising supervise supervised supervises supervising
comprise comprised comprises comprising revise revised revises revising devise devised devises
devising surprise surprised surprises surprising promise promised promises promising compromise
compromised compromises compromising improvise improvised improvising televise televised exercise
exercised exercises exercising excise demise premise premises paradise franchise franchised
franchises merchandise expertise enterprise enterprises otherwise likewise wise concise precise
arise arises arising raise raised raises raising praise praised praises appraise appraised
appraising noise poise poised cruise disguise disguised guise rise rises rising despise chastise
anise bruise bruised cuisine treatise reprise merchandising merchandised advertise advertised
advertises advertising franchising enterprising surmise apprise apprised despised exercising
televising improvising supervisory""".split())
IZE_EXEMPT = set("""size sized sizes sizing prize prized prizes seize seized seizes seizing capsize
downsize downsized downsizing resize resized resizing oversize oversized maize baize""".split())
_ISE = re.compile(r"\b\w*is(?:ation|ational|ations|e|es|ed|ing)\b", re.I)
_LYSE = re.compile(r"\b\w*lys(?:e|ed|es|ing)\b", re.I)
_IZE = re.compile(r"\b\w*iz(?:ation|ational|ations|e|es|ed|ing)\b", re.I)
_LYZE = re.compile(r"\b\w*lyz(?:e|ed|es|ing)\b", re.I)


def _words(rx, text, exempt, allow):
    return [m.group(0) for m in rx.finditer(text)
            if m.group(0).lower() not in exempt and m.group(0).lower() not in allow]


def uk_forms(text, allow=()):
    allow = {a.lower() for a in allow}
    hits = _words(_ISE, text, ISE_EXEMPT, allow) + _words(_LYSE, text, set(), allow)
    hits += [w for w in re.findall(r"[A-Za-z]+", text)
             if w.lower() in UK_TO_US and w.lower() not in allow]
    return sorted(set(hits), key=str.lower)


def us_forms(text, allow=()):
    allow = {a.lower() for a in allow}
    hits = _words(_IZE, text, IZE_EXEMPT, allow) + _words(_LYZE, text, set(), allow)
    hits += [w for w in re.findall(r"[A-Za-z]+", text)
             if w.lower() in US_ONLY and w.lower() not in allow]
    return sorted(set(hits), key=str.lower)


def detect_spelling(text):
    """Return "UK", "US" or None from the job ad's own spelling."""
    uk, us = len(uk_forms(text)), len(us_forms(text))
    if uk > us:
        return "UK"
    if us > uk:
        return "US"
    return None


# ---------------------------------------------------------------- text checks
def inflections(stem):
    f = {stem, stem + "s", stem + "ed", stem + "ing", stem + "d"}
    if stem.endswith("e"):
        f.add(stem[:-1] + "ing")
    if stem.endswith("y"):
        f |= {stem[:-1] + "ied", stem[:-1] + "ies"}
    return f


def split_sentences(text):
    t = re.sub(r"\b([A-Z])\.(?=[A-Z]\.)", r"\1§", text or "")
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"(])', t.strip())
    return [p.replace("§", ".") for p in parts if p.strip()]


class Ctx(object):
    def __init__(self, cfg, spelling, allow_spelling):
        self.cfg = cfg
        self.checks = cfg["checks"]
        self.spelling = spelling
        self.allow = allow_spelling
        self.tier2 = []
        first = (cfg.get("name") or "").split()
        self.first_name = first[0] if first else ""


def check_text(ctx, label, text, bullet=False):
    low = (text or "").lower()
    u = BANNED_UNICODE.findall(text or "")
    block(not u, "%s: unicode symbols" % label, "remove %s; write it in words" % u)
    for s in SLOP:
        block(s not in low, "%s: AI slop phrase" % label, "'%s' - name the specific thing" % s.strip())
    for h in HYPE:
        block(h not in low, "%s: hype word" % label, "'%s'" % h)
    for w in ctx.checks.get("banned_words", []):
        block(not re.search(r"\b%s\b" % re.escape(w.lower()), low), "%s: banned word" % label,
              "'%s' (my/config.json checks.banned_words)" % w)
    for term, better in (ctx.checks.get("internal_terms") or {}).items():
        block(not re.search(r"\b%s\b" % re.escape(term.lower()), low),
              "%s: internal codename" % label, "'%s' - write '%s'" % (term, better))
    if ctx.checks.get("no_em_dash", True):
        block("—" not in text and "– " not in text, "%s: em dash" % label,
              "use a conjunction or a full stop")
    if ctx.checks.get("no_semicolon", True):
        block(";" not in text, "%s: semicolon" % label, "use a conjunction or split the sentence")
    if ctx.checks.get("no_comma_before_and", True):
        block(not re.search(r",\s+and\b", text), "%s: comma before 'and'" % label,
              "drop the comma before 'and'")
    for m in re.finditer(r",\s+([a-z]+ing)\b", text):
        block(m.group(1) not in PARTICIPLES, "%s: comma + -ing afterthought" % label,
              "', %s' - join with 'and' plus a past verb" % m.group(1))
    for p in SELF_DEPRECATION:
        m = re.search(p, low)
        block(not m, "%s: names a gap" % label,
              "'%s' - never name what you have not done; stay silent on it" % (m.group(0) if m else ""))
    for p in PUT_DOWN:
        m = re.search(p, low)
        block(not m, "%s: put-down construction" % label,
              "'%s' - state the strength on its own" % (m.group(0) if m else ""))
    if ctx.spelling == "US":
        for w in uk_forms(text, ctx.allow):
            block(False, "%s: UK spelling in a US resume" % label, "'%s'" % w)
    elif ctx.spelling == "UK":
        for w in us_forms(text, ctx.allow):
            block(False, "%s: US spelling in a UK resume" % label, "'%s'" % w)
    words = set(re.sub(r"[^a-z ]", " ", low).split())
    for stem in TIER1 + PROCESS_VERBS:
        hits = words & inflections(stem)
        block(not hits, "%s: banned verb" % label, "'%s'" % ", ".join(sorted(hits)))
    ctx.tier2 += [s for s in TIER2 if words & inflections(s)]
    if ctx.first_name and len(ctx.first_name) > 2:
        block(not re.search(r"\b%s\b" % re.escape(ctx.first_name), text),
              "%s: your own name in the text" % label, "write in first person or as a fragment")


def check_sentences(label, text):
    for sn in split_sentences(text):
        n, head = wc(sn), " ".join(sn.split()[:8])
        block(n <= 30, "%s: sentence over 30 words" % label, "%dw '%s...' - split it" % (n, head))
        warn(n <= 25 or n > 30, "%s: sentence above 25 words" % label, "%dw '%s...'" % (n, head))
        ands = len(re.findall(r"\band\b", sn, re.I))
        block(ands < 4, "%s: %dx 'and' in one sentence" % (label, ands), "'%s...' - split it" % head)
        ings = [w for w in re.findall(r"\b([a-z]+ing)\b", sn) if w not in ING_NOUNS]
        warn(len(ings) < 3, "%s: -ing chain" % label, "%s - use past verbs" % ings)


def is_past_verb(word):
    w = re.sub(r"[^A-Za-z\-]", "", word).lower()
    last = w.split("-")[-1]
    return bool(last) and (last.endswith("ed") or last in IRREGULAR_PAST)


IDENTITY = re.compile(r"\b(leader|manager|partner|director|head|lead|owner|specialist|architect|"
                      r"consultant|analyst|engineer|scientist|officer|executive|designer|strategist|"
                      r"advisor|adviser|professional|expert|coordinator|administrator|accountant|"
                      r"controller|planner|developer|researcher|nurse|teacher|marketer)s?\b", re.I)
BAD_OPENER = re.compile(r"(over|more|nearly|almost|with|having|across|building|driving|leading|"
                        r"delivering|turning|combining|bringing|spanning|seasoned|experienced|"
                        r"results-driven|accomplished|a\s+decade|two\s+decades)\b", re.I)


# ---------------------------------------------------------------- content mode
def validate_content(path, my, jd_arg):
    cfg = common.load_config(my)
    c = common.load_json(path)
    ev_path = os.path.join(my, "evidence.json")
    ev = common.load_json(ev_path) if os.path.exists(ev_path) else {}
    block(bool(ev), "evidence.json exists", "run python3 scripts/build_evidence.py first")
    b = cfg["budgets"]

    # Spelling follows the job ad.
    jd_text = ""
    jd_file = jd_arg or c.get("jd_file")
    if jd_file:
        p = jd_file if os.path.isabs(jd_file) else os.path.join(os.path.dirname(os.path.abspath(path)), jd_file)
        if os.path.exists(p):
            jd_text = open(p, encoding="utf-8").read()
        else:
            warn(False, "job ad file", "not found: %s" % p)
    detected = detect_spelling(jd_text) if jd_text else None
    spelling = (c.get("spelling") or detected or cfg["checks"].get("spelling_default") or "US").upper()
    if detected:
        block(spelling == detected, "spelling follows the job ad",
              "the job ad uses %s spelling but content.json says %s" % (detected, spelling))
    ctx = Ctx(cfg, spelling, c.get("allow_spelling", []))
    for n in common.NOTES:
        warn(False, "config", n)
    print("Spelling: %s (%s)" % (spelling, "from the job ad" if detected else
                                 "content.json" if c.get("spelling") else "default"))

    def cited_ok(label, item):
        cited = item.get("evidence", [])
        unknown = [e for e in cited if e not in ev]
        block(not unknown, "%s: evidence IDs exist" % label, "unknown: %s" % unknown)
        unconf = [e for e in cited if e in ev and ev[e]["status"] != "confirmed"]
        block(not unconf, "%s: evidence confirmed" % label, "not confirmed yet: %s" % unconf)
        return " ".join(ev[e]["text"] + " " + ev[e]["claim"] for e in cited if e in ev)

    pitch, mot = c.get("pitch", {}), c.get("motivation", {})
    pt, mt = pitch.get("text", ""), mot.get("text", "")
    pw, mw = wc(pt), wc(mt)
    block(b["pitch"][0] <= pw <= b["pitch"][1], "pitch word count", "%dw (need %s)" % (pw, b["pitch"]))
    block(b["motivation"][0] <= mw <= b["motivation"][1], "motivation word count",
          "%dw (need %s)" % (mw, b["motivation"]))
    block(b["overview"][0] <= pw + mw <= b["overview"][1], "pitch + motivation combined",
          "%dw (need %s)" % (pw + mw, b["overview"]))

    first = pt.lstrip().split()[0] if pt.strip() else ""
    bad_open = bool(re.match(r"\d", pt.lstrip())) or bool(BAD_OPENER.match(pt.lstrip())) \
        or bool(re.match(r"\w+ing$", first, re.I))
    block(not bad_open, "pitch opens with who you are",
          "opens with '%s' - start with your professional identity, e.g. 'Senior Finance Leader with...'" % first)
    warn(bool(IDENTITY.search(" ".join(pt.split()[:8]))), "pitch identity noun in the first words",
         "expected a role noun such as Leader, Manager, Analyst")
    block(not re.search(r"\b(I|my|me)\b", pt), "pitch has no 'I' or 'my'", "write the pitch as a fragment")
    years = common.career_years(cfg.get("career_start"))
    if cfg["checks"].get("years_in_pitch", True) and years:
        stated = [int(x) for x in re.findall(r"\b(\d+)\+\s*years\b", " ".join(pt.split()[:20]))]
        block(any(k <= years for k in stated), "pitch carries your total years",
              "add '%d+ years' to the opening sentence (career_start %s)" % (years, cfg.get("career_start")))
        block(not any(k > years for k in stated[:1]), "pitch years not above your real total",
              "you have %d full years since %s" % (years, cfg.get("career_start")))
        warn(not stated or stated[0] == years, "pitch years are current",
             "you now have %d+ years; update the figure" % years)
    block(bool(re.search(r"\b(I|my)\b", mt)), "motivation is first person", "no 'I' or 'my' found")

    # Motivation opener: one compressed sentence, then straight to you; never lecture.
    sents = split_sentences(mt)
    lead = []
    for sn in sents:
        if re.search(r"\b(I|my|me)\b", sn):
            break
        lead.append(sn)
    block(len(lead) <= 1, "motivation: one context sentence before 'I'",
          "%d sentences before the first 'I' - compress to one" % len(lead))
    if lead:
        block(wc(lead[0]) <= 25, "motivation: opening sentence length", "%dw > 25w" % wc(lead[0]))
    for p in LECTURING:
        m = re.search(p, mt, re.I)
        block(not m, "motivation: explains their job to them",
              "'%s' - say what you see, never what they got wrong" % (m.group(0) if m else ""))
    if cfg["checks"].get("no_headcount_in_summary", True):
        for lbl, t in [("pitch", pt), ("motivation", mt)]:
            m = HEADCOUNT.search(t)
            block(not m, "%s: no headcount" % lbl,
                  "'%s' - write 'led business and technology teams'" % (m.group(0) if m else ""))
    for lbl, item in (("pitch", pitch), ("motivation", mot)):
        backing = cited_ok(lbl, item)
        nums = common.numeric_tokens(item.get("text", ""))
        total = re.findall(r"\b(\d+)\+\s*years\b", " ".join(pt.split()[:20]))
        if lbl == "pitch" and total and years and int(total[0]) <= years:
            nums -= {total[0]}       # the total-years anchor comes from career_start
        missing = nums - common.numeric_tokens(backing)
        block(not missing, "%s: numbers backed by cited evidence" % lbl,
              "uncited numbers %s" % sorted(missing))
    check_sentences("pitch", pt)
    check_sentences("motivation", mt)
    warn(len(re.findall(r",", pt)) <= 4, "pitch comma count", "prefer conjunctions")

    full = " ".join([pt, mt, c.get("jd_title", "")] + list(c.get("capabilities", []))
                    + list(c.get("leadership_strengths", []))
                    + [x.get("text", "") for bl in c.get("bullets", {}).values() for x in bl]).lower()
    for term in c.get("must_haves", []):
        block(term.lower() in full, "must-have term appears verbatim", "missing '%s'" % term)
    warn(bool(c.get("must_haves")), "must_haves listed", "list the job ad's 3 to 5 must-have terms")

    caps = c.get("capabilities", [])
    block(len(caps) <= b["capabilities_max"], "capability count", "%d > %d" % (len(caps), b["capabilities_max"]))
    for cap in caps:
        block(len(cap) <= b["capability_chars"], "capability fits the grid",
              "'%s' = %d characters > %d" % (cap, len(cap), b["capability_chars"]))
        block(wc(cap) <= b["capability_words"], "capability length", "'%s'" % cap)

    ls = c.get("leadership_strengths") or cfg.get("leadership_strengths") or []
    if cfg["sections"].get("leadership_strengths", True):
        warn(bool(ls), "leadership strengths present",
             "none in config, so the section will be left out; add 3 to 5 to my/config.json or switch the section off")
        block(len(ls) <= b["leadership_max"], "leadership strengths count", "%d > %d" % (len(ls), b["leadership_max"]))
        for i, t in enumerate(ls):
            block(wc(t) <= b["leadership_words"], "leadership strength %d length" % (i + 1), "%dw" % wc(t))
            block(not re.search(r"\b(I|my|me)\b", t), "leadership strength %d has no 'I'" % (i + 1), t[:40])

    dyn = [("pitch", pt), ("motivation", mt)] + [("capability '%s'" % x, x) for x in caps] \
        + [("leadership strength %d" % (i + 1), t) for i, t in enumerate(c.get("leadership_strengths", []))]
    note = c.get("availability_note")
    if note:
        dyn.append(("availability note", note))

    role_ids = [r["id"] for r in cfg["roles"]]
    block(bool(role_ids), "config has roles", "add your roles to my/config.json")
    for extra in set(c.get("bullets", {})) - set(role_ids):
        block(False, "bullets for an unknown role", "'%s' is not a role id in my/config.json" % extra)
    for role in cfg["roles"]:
        lo, hi = role["bullets"]
        bl = c.get("bullets", {}).get(role["id"], [])
        block(lo <= len(bl) <= hi, "%s bullet count (%s)" % (role["id"], role["title"]),
              "%d (need %d to %d)" % (len(bl), lo, hi))
        for i, x in enumerate(bl):
            t, lbl = x.get("text", ""), "%s[%d]" % (role["id"], i + 1)
            dyn.append((lbl, t))
            block(wc(t) <= role["max_words"], "%s length" % lbl, "%dw > %dw" % (wc(t), role["max_words"]))
            first_word = t.split()[0] if t.split() else ""
            block(is_past_verb(first_word), "%s starts with a past-tense verb" % lbl,
                  "opens with '%s'" % first_word)
            block(not re.search(r"\b(I|my|me)\b", t), "%s has no 'I'" % lbl, "")
            cap = cfg["checks"].get("bullet_comma_cap", 1)
            if cap is not None and cap >= 0:
                block(t.count(",") <= cap, "%s comma count" % lbl,
                      "%d commas > %d - join with a conjunction" % (t.count(","), cap))
            block(bool(x.get("evidence")), "%s cites evidence" % lbl, "no evidence IDs")
            backing = cited_ok(lbl, x)
            missing = common.numeric_tokens(t) - common.numeric_tokens(backing)
            block(not missing, "%s numbers backed by cited evidence" % lbl,
                  "uncited numbers %s" % sorted(missing))
    for lbl, t in dyn:
        check_text(ctx, lbl, t)
    block(len(ctx.tier2) <= 1, "overused verbs at most once per resume", "found: %s" % ctx.tier2)
    block(wc(c.get("jd_title", "")) >= 1, "jd_title present", "copy the job title from the ad verbatim")


# ---------------------------------------------------------------- docx mode
def validate_docx(path, my, jd_title):
    from docx import Document
    from docx.oxml.ns import qn
    cfg = common.load_config(my)
    d = Document(path)
    full = "\n".join(p.text for p in d.paragraphs)
    total = wc(full)
    lo, hi = cfg["budgets"]["document"]
    warn(total >= lo, "document word count floor", "%dw below %d - the page may look thin" % (total, lo))
    block(total <= hi, "document word count ceiling", "%dw > %d - it will spill past two pages" % (total, hi))
    for ph in PLACEHOLDERS:
        block(ph not in full, "no placeholder text", "'%s' shipped" % ph)
    if cfg.get("name") != "John Doe":
        for s in SAMPLE_MARKERS:
            block(s not in full, "no sample (John Doe) content", "'%s' still in the file" % s)
    ghosts = [i for i, p in enumerate(d.paragraphs)
              if p._element.find(".//" + qn("w:numPr")) is not None and not p.text.strip()]
    block(not ghosts, "no empty bullet rows", "empty bullets at paragraphs %s" % ghosts)
    if cfg["checks"].get("no_em_dash", True):
        block("—" not in full, "no em dash anywhere", "%d found" % full.count("—"))
    if cfg["checks"].get("no_semicolon", True):
        block(";" not in full, "no semicolon anywhere", "%d found" % full.count(";"))
    if cfg["checks"].get("no_comma_before_and", True):
        hits = re.findall(r"[^,\n]{0,30},\s+and\b", full)
        block(not hits, "no comma before 'and' (static text too)", "%s" % hits[:2])
    block(cfg.get("name", "") in full, "your name is on the page", cfg.get("name", ""))
    for key in ("phone", "email"):
        v = cfg["contact"].get(key)
        if v:
            block(v in full, "contact %s on the page" % key, v)
    for r in cfg["roles"]:
        block(r["title"] in full, "role title present", r["title"])
    if jd_title:
        block(jd_title in full, "job title present verbatim", "'%s' not found" % jd_title)


def main():
    sys.stdout.reconfigure(line_buffering=True)
    args = sys.argv[1:]
    if len(args) < 2 or args[0] not in ("content", "docx"):
        print(__doc__)
        sys.exit(2)

    def opt(name):
        return args[args.index(name) + 1] if name in args else None
    my = common.my_dir(opt("--my"))
    if args[0] == "content":
        validate_content(args[1], my, opt("--jd"))
    else:
        validate_docx(args[1], my, opt("--title"))
    fails = [r for r in results if r[0] == "BLOCK"]
    warns = [r for r in results if r[0] == "WARN"]
    for status, label, detail in results:
        if status != "PASS":
            print("%-5s | %s%s" % (status, label, (" - " + detail) if detail else ""))
    print("\n%d checks: %d pass, %d warn (look, do not loop), %d BLOCK"
          % (len(results), len(results) - len(fails) - len(warns), len(warns), len(fails)))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
