#!/usr/bin/env python3
"""Build the Word resume from content.json and my/config.json. Code only, no AI.

USAGE
    python3 scripts/generate.py my/applications/Acme/content.json [--my PATH] [--no-tracker]

What it does
  1. Runs the content checks (scripts/validate.py content). A BLOCK stops it.
  2. Copies your master (my/templates/, made by make_masters.py; else templates/), writes your name, contact line, roles,
     education, certifications, skills and languages from my/config.json and the
     application text from content.json. Any number of roles works: role blocks are
     rebuilt from the template's first role.
  3. Saves my/applications/<Company>/<Prefix>_<Company>_<Title>.docx next to a copy of
     content.json, then runs the document checks.
  4. Adds or updates the row in my/JobTracker.xlsx.

Never edit a generated file by hand to fix a count: fix content.json and run this again.
"""
import copy
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

from docx import Document  # noqa: E402
from docx.opc.constants import RELATIONSHIP_TYPE as RT  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402

HEADINGS = ["Summary", "Core Competencies", "Leadership Strengths", "Professional Experience",
            "Certifications", "Education", "Technical Skills", "Languages"]


# ---------------------------------------------------------------- small helpers
def sr(para, text):
    """Replace a paragraph's text but keep the first run's formatting."""
    runs = para.runs
    if not runs:
        para.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""


def clone_rpr(src_run, dst_run):
    old = dst_run._r.find(qn("w:rPr"))
    if old is not None:
        dst_run._r.remove(old)
    rpr = src_run._r.find(qn("w:rPr"))
    if rpr is not None:
        dst_run._r.insert(0, copy.deepcopy(rpr))


def set_lead_bold(para, text):
    """First sentence bold, the rest normal, both in the template run's font."""
    cut = text.find(". ")
    lead, rest = (text, "") if cut == -1 else (text[:cut + 1], text[cut + 1:])
    base = para.runs[0]
    base.text, base.bold = lead, True
    for r in para.runs[1:]:
        r._r.getparent().remove(r._r)
    if rest:
        nr = para.add_run(rest)
        clone_rpr(base, nr)
        nr.bold = False


def delete(el_or_para):
    el = getattr(el_or_para, "_element", el_or_para)
    el.getparent().remove(el)


def is_bullet(p):
    return p._element.find(".//" + qn("w:numPr")) is not None


def heading_index(doc, title):
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip().lower() == title.lower():
            return i
    return None


def section_body(doc, title):
    """(heading paragraph, [body paragraphs]) up to the next known heading."""
    paras = doc.paragraphs
    h = heading_index(doc, title)
    if h is None:
        return None, []
    body = []
    for p in paras[h + 1:]:
        if p.text.strip() in HEADINGS:
            break
        body.append(p)
    return paras[h], body


def para_from(proto_el, doc):
    from docx.text.paragraph import Paragraph
    el = copy.deepcopy(proto_el)
    return el, Paragraph(el, doc._body)


# ---------------------------------------------------------------- sections
def fill_contact(doc, cfg):
    p = doc.paragraphs[1]
    c = cfg["contact"]
    parts = [x for x in (c.get("location"), c.get("phone"), c.get("email")) if x]
    li = c.get("linkedin", "")
    first_run = next((r for r in p.runs), None)
    hyper = p._p.find(qn("w:hyperlink"))
    for child in list(p._p):
        if child.tag in (qn("w:r"), qn("w:proofErr")):
            p._p.remove(child)
    text = " | ".join(parts) + (" | " if li and parts else "")
    nr = p.add_run(text)
    if first_run is not None:
        clone_rpr(first_run, nr)
    if hyper is not None:
        p._p.remove(hyper)
        if li:
            url = li if li.startswith("http") else "https://www." + li.replace("www.", "")
            old_rid = hyper.get(qn("r:id"))
            rid = doc.part.relate_to(url, RT.HYPERLINK, is_external=True)
            hyper.set(qn("r:id"), rid)
            runs = hyper.findall(qn("w:r"))
            for r in runs[1:]:
                hyper.remove(r)
            if runs:
                for t in runs[0].findall(qn("w:t")):
                    runs[0].remove(t)
                from docx.oxml import OxmlElement
                t = OxmlElement("w:t")
                t.text = li
                runs[0].append(t)
            p._p.append(hyper)
            if old_rid and old_rid != rid:
                doc.part.drop_rel(old_rid)
        else:
            old_rid = hyper.get(qn("r:id"))
            if old_rid:
                doc.part.drop_rel(old_rid)
    elif li:
        nr2 = p.add_run(li)
        clone_rpr(nr, nr2)


def fill_summary(doc, c, cfg):
    h = heading_index(doc, "Summary")
    paras = doc.paragraphs
    pitch_p, mot_p, note_p = paras[h + 1], paras[h + 2], paras[h + 3]
    set_lead_bold(pitch_p, c["pitch"]["text"])
    set_lead_bold(mot_p, c["motivation"]["text"])
    note = c.get("availability_note", cfg.get("availability_note", ""))
    if note:
        sr(note_p, note)
    else:
        delete(note_p)


def fill_competencies(doc, caps):
    h = heading_index(doc, "Core Competencies")
    paras = doc.paragraphs
    rows = [p for p in paras[h + 1:h + 4] if "▪" in p.text or "\t" in p.text]
    if not caps:
        for r in rows:
            delete(r)
        delete(paras[h])
        return
    runs0 = rows[0].runs
    mark = next((r for r in runs0 if "▪" in r.text), runs0[0])
    textr = next((r for r in runs0 if r.text.strip() and "▪" not in r.text), runs0[-1])
    mark_rpr, text_rpr = mark._r.find(qn("w:rPr")), textr._r.find(qn("w:rPr"))

    def style(run, rpr):
        if rpr is not None:
            run._r.insert(0, copy.deepcopy(rpr))
    for n, row in enumerate(rows):
        for r in row._p.findall(qn("w:r")):
            row._p.remove(r)
        for j, item in enumerate(caps[n * 3:(n + 1) * 3]):
            if j:
                style(row.add_run("\t"), text_rpr)
            style(row.add_run("▪ "), mark_rpr)
            style(row.add_run(item), text_rpr)
    for row in reversed(rows):
        if not row.text.strip():
            delete(row)


def rebuild_list(doc, title, items, writer, keep=True):
    """Replace the lines under a heading with one cloned line per item."""
    head, body = section_body(doc, title)
    if head is None:
        return
    if not keep or not items:
        for p in body:
            delete(p)
        delete(head)
        return
    proto = next((p for p in body if p.text.strip()), body[0] if body else None)
    if proto is None:
        return
    proto_el = copy.deepcopy(proto._element)
    for p in body:
        delete(p)
    anchor = head._element
    for item in items:
        el, para = para_from(proto_el, doc)
        writer(para, item)
        anchor.addnext(el)
        anchor = el


def write_two_part(para, first, second, sep=""):
    runs = para.runs
    if len(runs) >= 2:
        runs[0].text = first
        runs[1].text = sep + second if second else ""
        for r in runs[2:]:
            r.text = ""
    else:
        sr(para, first + (sep + second if second else ""))


def fill_experience(doc, cfg, bullets):
    head, body = section_body(doc, "Professional Experience")
    title_p = next(p for p in body if p.text.strip() and not is_bullet(p))
    i = body.index(title_p)
    company_p = body[i + 1]
    bullet_p = next(p for p in body[i + 2:] if is_bullet(p))
    protos = [copy.deepcopy(x._element) for x in (title_p, company_p, bullet_p)]
    for p in body:
        delete(p)
    anchor = head._element
    for role in cfg["roles"]:
        el, para = para_from(protos[0], doc)
        sr(para, role["title"])
        para.paragraph_format.keep_with_next = True
        anchor.addnext(el)
        anchor = el
        el, para = para_from(protos[1], doc)
        where = ", ".join(x for x in (role["company"], role.get("location", "")) if x)
        dates = " - ".join(x for x in (role.get("start", ""), role.get("end", "")) if x)
        runs = para.runs
        tab_i = next((k for k, r in enumerate(runs) if "\t" in r.text), None)
        if tab_i is not None and tab_i + 1 < len(runs):
            runs[0].text = where
            for r in runs[1:tab_i]:
                r.text = ""
            runs[tab_i].text = "\t"
            runs[tab_i + 1].text = dates
            for r in runs[tab_i + 2:]:
                r.text = ""
        else:
            sr(para, where + "\t" + dates)
        para.paragraph_format.keep_with_next = True
        anchor.addnext(el)
        anchor = el
        for b in bullets.get(role["id"], []):
            el, para = para_from(protos[2], doc)
            sr(para, b["text"])
            anchor.addnext(el)
            anchor = el


def build(doc, c, cfg):
    sr(doc.paragraphs[0], cfg["name"])
    fill_contact(doc, cfg)
    t = heading_index(doc, "Summary")
    sr(doc.paragraphs[t - 1], c["jd_title"])
    fill_summary(doc, c, cfg)
    fill_competencies(doc, c.get("capabilities", []))
    ls = c.get("leadership_strengths") or cfg.get("leadership_strengths") or []
    rebuild_list(doc, "Leadership Strengths", ls, sr, cfg["sections"].get("leadership_strengths", True))
    fill_experience(doc, cfg, c.get("bullets", {}))
    rebuild_list(doc, "Certifications", cfg.get("certifications", []), sr,
                 cfg["sections"].get("certifications", True))
    rebuild_list(doc, "Education", cfg.get("education", []),
                 lambda p, e: write_two_part(p, e.get("degree", ""), e.get("years", ""), "\t"),
                 cfg["sections"].get("education", True))
    rebuild_list(doc, "Technical Skills", cfg.get("skills", []),
                 lambda p, s: write_two_part(p, s.get("label", "") + ": ", s.get("items", "")),
                 cfg["sections"].get("skills", True))
    langs = [cfg["languages"]] if cfg.get("languages") else []
    rebuild_list(doc, "Languages", langs, sr, cfg["sections"].get("languages", True))
    for default, new in (cfg.get("section_titles") or {}).items():
        i = heading_index(doc, default)
        if i is not None:
            sr(doc.paragraphs[i], new)
    cp = doc.core_properties
    cp.author = cp.last_modified_by = cfg["name"]
    cp.title, cp.subject, cp.keywords, cp.comments, cp.category = "Resume", "", "", "", ""
    return doc


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        print(__doc__)
        sys.exit(2)
    sys.stdout.reconfigure(line_buffering=True)
    content_path = os.path.abspath(args[0])
    my = common.my_dir(args[args.index("--my") + 1] if "--my" in args else None)
    here = os.path.dirname(os.path.abspath(__file__))
    myarg = ["--my", my]
    r = subprocess.run([sys.executable, os.path.join(here, "validate.py"), "content", content_path] + myarg)
    if r.returncode != 0:
        sys.exit("STOPPED: content checks failed. Fix content.json and run again.")
    cfg = common.load_config(my)
    c = common.load_json(content_path)
    tpl = c.get("template") or cfg.get("template") or "resume_v3.docx"
    # Your own masters (scripts/make_masters.py) come first, then the John Doe layouts.
    tpl_path = tpl if os.path.isabs(tpl) else next(
        (p for p in (os.path.join(my, "templates", tpl), os.path.join(common.ROOT, "templates", tpl))
         if os.path.exists(p)), "")
    if not os.path.exists(tpl_path):
        sys.exit("Template not found: %s" % tpl_path)
    outdir = common.application_dir(my, c["company"])
    os.makedirs(outdir, exist_ok=True)
    name = "%s_%s_%s" % (cfg["file_prefix"], common.slug(c["company"]),
                         c.get("file_slug") or common.slug(c["jd_title"]))
    out = os.path.join(outdir, name + ".docx")
    doc = Document(tpl_path)
    build(doc, c, cfg)
    doc.save(out)
    archived = os.path.join(outdir, "content_%s.json" % (c.get("file_slug") or common.slug(c["jd_title"])))
    if os.path.abspath(content_path) != os.path.abspath(archived):
        shutil.copy(content_path, archived)
    print("Saved: %s" % out)
    r = subprocess.run([sys.executable, os.path.join(here, "validate.py"), "docx", out,
                        "--title", c["jd_title"]] + myarg)
    if r.returncode != 0:
        sys.exit("Document checks FAILED. Fix content.json and run again; never patch the file.")
    if "--no-tracker" not in args and os.path.exists(os.path.join(my, "JobTracker.xlsx")):
        subprocess.run([sys.executable, os.path.join(here, "tracker.py"), "created",
                        "--company", c["company"], "--title", c["jd_title"],
                        "--file", os.path.basename(out)] + myarg)
    print("All checks green.")


if __name__ == "__main__":
    main()
