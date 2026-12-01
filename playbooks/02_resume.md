# Playbook 02: a resume for one job ad

The order of operations is `rules/PROCESS.md` section 1. This playbook is the hands-on version.
Read `my/LEARNINGS.md`, `my/EVIDENCE.md` and `my/PROFILE.md` fresh before you start.

## 1. Save the job ad
Create `my/applications/<Company>/` and save the full ad text as `job_ad.txt`. The folder
name is the company name with spaces and punctuation removed, each word capitalized
("Wingtip Home" → `WingtipHome`), which is the folder the scripts use. If the applicant gave a link you cannot open, ask them to paste the text.
Add a tracker row: `python3 scripts/tracker.py add --company "<Company>" --title "<exact title>"`,
adding `--link "<url>"` if the ad came from a link.

## 2. Fit analysis (show it, then wait)
Follow `rules/PROCESS.md` section 2: requirements in order of weight, the one theme, a gap
table with evidence IDs, the 9 competencies mapped to ad lines, register, spelling and any
persona questions this role needs. Keep it compact: a table and a few lines.

## 3. Questions
3 to 7 specific questions on the ad's heaviest requirements the evidence cannot yet prove.
Write every confirmed answer into `my/EVIDENCE.md` (new ID, `Status: confirmed`) and
`my/PROFILE.md`, then run `python3 scripts/build_evidence.py`.

## 4. Draft content.json
Write `my/applications/<Company>/content.json`. Shape: `evidence_kit/example/content_example.json`.

```json
{
  "company": "Exact Company Name",
  "jd_title": "Exact Job Title From The Ad",
  "jd_file": "job_ad.txt",
  "spelling": "US",
  "must_haves": ["3 to 5 terms copied from the ad"],
  "pitch": {"text": "...", "evidence": ["IDs"]},
  "motivation": {"text": "...", "evidence": ["IDs"]},
  "capabilities": ["9 phrases, 30 characters each at most"],
  "bullets": {"r1": [{"text": "...", "evidence": ["ID"]}], "r2": []}
}
```

- Motivation first, then pitch (RULES 8). Role ids come from `my/config.json`.
- If a role has less evidence than its bullet minimum, lower the minimum in `my/config.json`
  (`"bullets": [1, 6]`) and tell the applicant. Never write a thin bullet to fill a slot.
- Optional fields: `"template": "resume_v4.docx"`, `"leadership_strengths": [...]` (only with
  the applicant's agreement), `"availability_note": "..."`, `"allow_spelling": [...]`.

## 5. Validate
`python3 scripts/validate.py content my/applications/<Company>/content.json`

Fix every BLOCK in content.json and run again until it exits 0. Read the WARN lines once and
use judgment. Never loop on a warning.

## 6. Blind review
Run `playbooks/05_blind_review.md`. Adjudicate against the evidence, patch once, validate again.

## 7. Show the draft
Show the applicant the resume as clean text in reading order, then two or three lines on what
the reviewer raised and what you changed. Ask for approval or changes. Any correction they make
that should hold for the future goes into `my/LEARNINGS.md` now.

## 8. Generate
`python3 scripts/generate.py my/applications/<Company>/content.json`

It validates again, builds the Word file in the same folder, runs the document checks and
updates the tracker. A "word count floor" warning means the page is short: that is normal for a
short career or a thin evidence bank. Ask whether there is more evidence worth adding. Never pad. If a document check fails, fix content.json and run it again. Never edit
the .docx by hand.

## 9. Offer the extras
Ask whether they want a cover letter (playbook 03) or a referral note (playbook 04). When they
apply, update the tracker: `python3 scripts/tracker.py status --company "<Company>" --title "<title>" --status Applied`.
