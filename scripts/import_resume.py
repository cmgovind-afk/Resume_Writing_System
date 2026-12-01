#!/usr/bin/env python3
"""Turn your latest resume into plain text the AI can read: my/sources/<name>.txt

USAGE
    python3 scripts/import_resume.py path/to/your_resume.docx    (also .pdf, .txt, .md)

Most AI tools can read a PDF or Word file you upload directly; this script is for the ones that
cannot. It only extracts text. The AI then fills my/config.json and drafts my/EVIDENCE.md from
it and asks you only for what is missing (playbooks/01_setup.md, step 2).
PDF needs one extra library: python3 -m pip install --user pypdf
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402


def extract(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".docx":
        from docx import Document
        d = Document(path)
        lines = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                lines.append(" | ".join(c.text for c in row.cells))
        return "\n".join(lines)
    if ext == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError:
            sys.exit("Reading a PDF needs pypdf: python3 -m pip install --user pypdf\n"
                     "Or upload the PDF to your AI tool directly, or save it as .docx.")
        return "\n".join((pg.extract_text() or "") for pg in PdfReader(path).pages)
    if ext in (".txt", ".md"):
        return open(path, encoding="utf-8", errors="ignore").read()
    sys.exit("Unsupported file type %s. Save it as .docx, .pdf or .txt." % ext)


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        print(__doc__)
        sys.exit(2)
    my = common.my_dir(a[a.index("--my") + 1] if "--my" in a else None)
    src = os.path.abspath(a[0])
    os.makedirs(os.path.join(my, "sources"), exist_ok=True)
    text = extract(src)
    base = os.path.splitext(os.path.basename(src))[0]
    shutil.copy(src, os.path.join(my, "sources", os.path.basename(src)))
    out = os.path.join(my, "sources", base + ".txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print("Saved %d words of text to %s" % (len(text.split()), out))
    print("Next: ask your AI to read it and fill in your config and evidence (playbooks/01_setup.md).")


if __name__ == "__main__":
    main()
