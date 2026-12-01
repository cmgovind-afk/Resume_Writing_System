#!/usr/bin/env python3
"""End-to-end tests with invented applicants. Run: python3 tests/run_tests.py

Covers: John Doe on V3 and V4, a UK job ad, a 3-role career, a 9-role career, the tracker,
the cover letter and a set of planted errors the checks must catch. Uses temporary folders,
never your my/ folder.
"""
import copy
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = os.path.join(ROOT, "evidence_kit", "example")
PY = sys.executable
FAILED = []


def run(args):
    r = subprocess.run([PY] + args, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def expect(name, ok, detail=""):
    print("%s  %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        FAILED.append(name)
        if detail:
            print("      " + detail.strip().replace("\n", "\n      ")[:3000])


def years_now():
    t = datetime.date.today()
    return ((t.year - 2012) * 12 + (t.month - 9)) // 12


def make_my(config=None, extra_evidence=""):
    my = tempfile.mkdtemp(prefix="rws_test_")
    for d in ("sources", "applications"):
        os.makedirs(os.path.join(my, d))
    cfg = config or json.load(open(os.path.join(EX, "config.json")))
    json.dump(cfg, open(os.path.join(my, "config.json"), "w"), indent=2)
    shutil.copy(os.path.join(EX, "EVIDENCE.md"), os.path.join(my, "EVIDENCE.md"))
    if extra_evidence:
        with open(os.path.join(my, "EVIDENCE.md"), "a") as f:
            f.write("\n" + extra_evidence)
    shutil.copy(os.path.join(ROOT, "templates", "JobTracker.xlsx"), os.path.join(my, "JobTracker.xlsx"))
    code, out = run([os.path.join(ROOT, "scripts", "build_evidence.py"), "--my", my])
    assert code == 0, out
    return my


def example_content():
    c = json.load(open(os.path.join(EX, "content_example.json")))
    c["jd_file"] = os.path.join(EX, c["jd_file"])
    y = years_now()
    c["pitch"]["text"] = c["pitch"]["text"].replace("14+ years", "%d+ years" % y)
    return c


def write(my, name, obj):
    p = os.path.join(my, name)
    json.dump(obj, open(p, "w"), indent=2)
    return p


def generate(my, content_path):
    return run([os.path.join(ROOT, "scripts", "generate.py"), content_path, "--my", my])


def docx_text(path):
    from docx import Document
    return "\n".join(p.text for p in Document(path).paragraphs)


def test_john_doe():
    for tpl in ("resume_v3.docx", "resume_v4.docx"):
        my = make_my()
        c = example_content()
        c["template"] = tpl
        code, out = generate(my, write(my, "content.json", c))
        expect("John Doe generates on %s" % tpl, code == 0, out)
        files = [f for f in os.listdir(os.path.join(my, "applications", "TailspinOutdoor")) if f.endswith(".docx")]
        expect("file named JohnDoe_TailspinOutdoor_DirectorOfAnalyticsAndInsights.docx",
               files == ["JohnDoe_TailspinOutdoor_DirectorOfAnalyticsAndInsights.docx"], str(files))
        if files:
            t = docx_text(os.path.join(my, "applications", "TailspinOutdoor", files[0]))
            expect("all 4 roles and the title on the page (%s)" % tpl,
                   all(x in t for x in ("Head of Analytics and Insights", "Analytics Manager",
                                         "Senior Data Analyst", "Data Analyst",
                                         "Director of Analytics and Insights")))
        import openpyxl
        ws = openpyxl.load_workbook(os.path.join(my, "JobTracker.xlsx"))["Job Applications"]
        expect("tracker row written (%s)" % tpl, ws.cell(4, 2).value == "Tailspin Outdoor"
               and ws.cell(4, 13).value == "Yes", str([ws.cell(4, c).value for c in range(1, 15)]))
        shutil.rmtree(my)


def test_spelling():
    my = make_my()
    c = example_content()
    c["jd_file"] = os.path.join(EX, "job_ad_uk.txt")
    code, out = run([os.path.join(ROOT, "scripts", "validate.py"), "content", write(my, "c.json", c), "--my", my])
    expect("US resume against a UK job ad is blocked", code == 1 and "spelling follows the job ad" in out, out)
    uk = json.loads(json.dumps(c).replace("Analyzed", "Analysed").replace("call centers", "call centres")
                    .replace("modeling", "modelling"))
    uk["spelling"] = "UK"
    uk["company"], uk["jd_title"] = "Wingtip Home", "Head of Customer Analytics"
    uk["must_haves"] = ["customer segmentation", "forecasting", "Power BI"]
    code, out = run([os.path.join(ROOT, "scripts", "validate.py"), "content", write(my, "uk.json", uk), "--my", my])
    expect("UK resume against a UK job ad passes", code == 0, out)
    mixed = copy.deepcopy(uk)
    mixed["bullets"]["r1"][0]["text"] = mixed["bullets"]["r1"][0]["text"].replace("Led", "Organized and led", 1)
    code, out = run([os.path.join(ROOT, "scripts", "validate.py"), "content", write(my, "m.json", mixed), "--my", my])
    expect("a US spelling inside a UK resume is blocked", code == 1 and "US spelling in a UK resume" in out, out)
    shutil.rmtree(my)


def test_three_roles():
    cfg = json.load(open(os.path.join(EX, "config.json")))
    cfg["roles"] = cfg["roles"][:3]
    my = make_my(cfg)
    c = example_content()
    del c["bullets"]["r4"]
    for tpl in ("resume_v3.docx", "resume_v4.docx"):
        c["template"] = tpl
        code, out = generate(my, write(my, "content.json", c))
        expect("3-role career generates on %s" % tpl, code == 0, out)
        t = docx_text(os.path.join(my, "applications", "TailspinOutdoor",
                                   "JohnDoe_TailspinOutdoor_DirectorOfAnalyticsAndInsights.docx"))
        expect("Fabrikam role removed (%s)" % tpl, "Fabrikam" not in t)
    shutil.rmtree(my)


def test_nine_roles():
    cfg = json.load(open(os.path.join(EX, "config.json")))
    extra, c = "", example_content()
    c["bullets"]["r1"] = c["bullets"]["r1"][:4]
    c["bullets"]["r2"] = c["bullets"]["r2"][:2]
    c["bullets"]["r3"] = c["bullets"]["r3"][:1]
    for i in range(5, 10):
        cfg["roles"].append({"id": "r%d" % i, "title": "Analyst Level %d" % i, "company": "Sample Company %d" % i,
                             "location": "City Name, Country", "start": "January 200%d" % (i - 4),
                             "end": "December 200%d" % (i - 4)})
        extra += "### X-%d\n- Claim: Reported weekly sales for %d regional teams\n- Status: confirmed\n\n" % (i, i)
        c["bullets"]["r%d" % i] = [{"text": "Reported weekly sales for %d regional teams." % i, "evidence": ["X-%d" % i]}]
    c.pop("leadership_strengths", None)
    cfg["sections"] = {"leadership_strengths": False}
    my = make_my(cfg, extra)
    code, out = generate(my, write(my, "content.json", c))
    expect("9-role career generates", code == 0, out)
    t = docx_text(os.path.join(my, "applications", "TailspinOutdoor",
                               "JohnDoe_TailspinOutdoor_DirectorOfAnalyticsAndInsights.docx"))
    expect("all 9 roles on the page", all("Analyst Level %d" % i in t for i in range(5, 10)))
    expect("leadership section removed when switched off", "Leadership Strengths" not in t)
    shutil.rmtree(my)


def test_letter():
    my = make_my()
    c = example_content()
    write(my, "content_example.json", c)
    L = json.load(open(os.path.join(EX, "letter_example.json")))
    L["p1"] = L["p1"].replace("14+ years", "%d+ years" % years_now())
    p = write(my, "letter.json", L)
    code, out = run([os.path.join(ROOT, "scripts", "cover_letter.py"), "build", p, "--my", my])
    expect("cover letter checks and builds", code == 0, out)
    bad = dict(L, p2=L["p2"] + " I cut preparation from 5 days to 2.")
    code, out = run([os.path.join(ROOT, "scripts", "cover_letter.py"), "check", write(my, "bad.json", bad), "--my", my])
    expect("letter repeating resume numbers is blocked", code == 1 and "differ from the resume" in out, out)
    shutil.rmtree(my)


PLANTED = [
    ("r1", 0, "Spearheaded customer segmentation for 2.1 million loyalty members worth $9M.", "banned verb"),
    ("r1", 1, "Designed a markdown pricing model across 1,200 stores that lifted sell-through 7% in its first season.", "numbers backed"),
    ("r1", 2, "Redesigned the regional demand forecast — cut monthly preparation from 5 days to 2.", "em dash"),
    ("r1", 3, "Launched a dashboard for 300 managers; weekly use went from 40% to 85%.", "semicolon"),
    ("r1", 4, "Agreed 40 KPI definitions with finance, supply chain, and trading leads.", "comma before 'and'"),
    ("r1", 5, "Leading a generative AI assistant for 1,500 users.", "past-tense verb"),
    ("r2", 0, "Introduced a quarterly roadmap that met the challenge of unplanned requests.", "banned word"),
    ("r2", 1, "Rebuilt quote approvals around one pricing programme and cut approval time from 6 days to 1.", "UK spelling"),
    ("r2", 2, "Developed a stock report for 600 stores rather than a spreadsheet.", "put-down"),
    ("r3", 0, "Analyzed claims data across 3 call centers, improving first contact resolution.", "-ing afterthought"),
]


def test_planted_errors():
    my = make_my()
    c = example_content()
    for role, i, text, _ in PLANTED:
        c["bullets"][role][i]["text"] = text
    c["bullets"]["r3"][1]["evidence"] = ["MARGIN-UPLIFT"]
    c["bullets"]["r3"][2]["evidence"] = ["NO-SUCH-ID"]
    c["motivation"]["text"] = c["motivation"]["text"].replace(
        "I also launched", "I have no direct experience in outdoor retail but I also launched")
    c["pitch"]["text"] = c["pitch"]["text"].replace("Retail analytics and team leadership",
                                                    "Retail analytics with a team of 12 analysts")
    code, out = run([os.path.join(ROOT, "scripts", "validate.py"), "content", write(my, "bad.json", c), "--my", my])
    blocks = [l for l in out.splitlines() if l.startswith("BLOCK")]
    expect("planted errors stop the run", code == 1)
    for _, _, _, label in PLANTED:
        expect("caught: %s" % label, any(label in l for l in blocks), "\n".join(blocks))
    for label in ("evidence confirmed", "evidence IDs exist", "names a gap", "no headcount"):
        expect("caught: %s" % label, any(label in l for l in blocks), "\n".join(blocks))
    shutil.rmtree(my)


def test_personal_masters():
    swap = {"Northwind": "Bluebird", "Contoso": "Harbour", "Fabrikam": "Kestrel", "Tailspin": "Acme",
            "Example University": "Sample University"}

    def unsample(obj):
        s = json.dumps(obj)
        for a, b in swap.items():
            s = s.replace(a, b)
        return json.loads(s)
    cfg = unsample(json.load(open(os.path.join(EX, "config.json"))))
    cfg["file_prefix"] = ""
    cfg.update({"name": "Priya Sharma", "contact": {"location": "Leeds, United Kingdom", "phone": "+44 7700 900123",
                "email": "priya@example.org", "linkedin": "linkedin.com/in/priya-example"}})
    cfg["roles"][0]["start"], cfg["roles"][0]["end"] = "2021-04", "present"
    my = make_my(cfg)
    code, out = run([os.path.join(ROOT, "scripts", "make_masters.py"), "--my", my])
    expect("placeholder masters build", code == 0, out)
    from docx import Document
    d = Document(os.path.join(my, "templates", "resume_v3.docx"))
    t = "\n".join(p.text for p in d.paragraphs)
    rels = [r._target for r in d.part.rels.values() if r.is_external]
    expect("master carries the applicant's details", "Priya Sharma" in t and "+44 7700 900123" in t
           and "April 2021 - Present" in t, t[:400])
    expect("LinkedIn link points to the applicant", rels == ["https://www.linkedin.com/in/priya-example"], str(rels))
    expect("master shows placeholders, never John Doe's text", "[Pitch:" in t and "Tailspin" not in t
           and "John Doe" not in t)
    c = unsample(example_content())
    write(my, "master_content.json", c)
    code, out = run([os.path.join(ROOT, "scripts", "make_masters.py"), "--my", my])
    t = docx_text(os.path.join(my, "templates", "resume_v4.docx"))
    expect("master built from master_content.json", code == 0 and "[Pitch:" not in t and "Priya Sharma" in t, out)
    code, out = generate(my, write(my, "content.json", c))
    expect("generate starts from the personal master", code == 0, out)
    shutil.rmtree(my)


def test_masters_clean():
    for f in ("resume_v3.docx", "resume_v4.docx", "cover_letter.docx"):
        t = docx_text(os.path.join(ROOT, "templates", f))
        expect("%s holds only sample content" % f, "John Doe" in t)


if __name__ == "__main__":
    for t in (test_masters_clean, test_personal_masters, test_john_doe, test_spelling, test_three_roles, test_nine_roles,
              test_letter, test_planted_errors):
        print("\n== %s" % t.__name__)
        try:
            t()
        except Exception as e:  # one broken test must not hide the others
            expect("%s ran without crashing" % t.__name__, False, repr(e))
    print("\n%s: %d failed" % ("ALL PASSED" if not FAILED else "FAILURES", len(FAILED)))
    sys.exit(1 if FAILED else 0)
