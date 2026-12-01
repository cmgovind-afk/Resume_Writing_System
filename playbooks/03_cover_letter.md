# Playbook 03: a cover letter

Rules: `rules/COVER_LETTER.md`. Run only after the resume for the same ad is approved.

1. **Research the company** (RULES in COVER_LETTER.md section 6). Search the web if you can,
   or ask the applicant to paste the careers or values page. Save the notes with their sources
   to `my/applications/<Company>/company_research.md`.
2. **Draft** `my/applications/<Company>/letter.json` (shape: `evidence_kit/example/letter_example.json`).
   Set `"resume_content"` to the approved content file name, so the check can catch numbers the
   two documents share.
3. **Check:** `python3 scripts/cover_letter.py check my/applications/<Company>/letter.json`.
   Fix every BLOCK.
4. **Show the draft** as plain text and wait for approval.
5. **Build:** `python3 scripts/cover_letter.py build my/applications/<Company>/letter.json`.
6. If a job portal wants pasted text, give the approved text in a plain block too.
