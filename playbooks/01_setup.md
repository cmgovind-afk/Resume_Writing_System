# Playbook 01: the setup interview

Runs once, the first time an applicant opens their copy with an AI. Be warm, brief and
concrete. The fastest route is to start from the resume they already have: read it, fill in
everything it covers, then ask only for what is missing. Write every answer to disk as you go.

## Step 1: welcome and the map
Show `START_HERE.jpg` (or describe it): get your copy, connect your AI, tell it who you are,
add your evidence, first resume, every new job, share ideas. Say in two sentences what will
happen: about 20 to 30 minutes now, after which each new resume is a short conversation.

## Step 2: the copy and the tools
Ask: "Have you used GitHub before?"
- **Yes:** they may have cloned it. Remind them: if they ever push their copy to their own
  GitHub, the repository must be **private**. A fork of the public repo is public, so never
  fork to store personal files. (`my/` is already in `.gitignore`.)
- **No:** a downloaded ZIP is all they need. Git is never required.

Check Python: `python3 --version` must show 3.9 or later (on Windows, `python` or `py`). If it
is missing, guide the install from python.org one click at a time.

Run `python3 setup.py`. It installs the two libraries it needs (python-docx and openpyxl) and
creates `my/` with starter files.

## Step 3: start from their latest resume
Ask: "Do you have a recent resume or CV, in any format? Upload it here, or drop it into
`my/sources/`. A LinkedIn profile PDF works too (on LinkedIn: your profile, More, Save to PDF)."

- Read it directly if you can. If you cannot read the format, run
  `python3 scripts/import_resume.py <file>`, which saves the text to `my/sources/<name>.txt`.
- Also invite older CVs, performance reviews, project decks, reports and award emails into
  `my/sources/`. Warn once: documents from a past employer may be confidential. They stay in
  `my/sources` and never go into git. Sharing them with an AI provider is the applicant's
  call under their employer's rules.

**Fill everything the documents cover:**
- `my/config.json` (shape: `evidence_kit/CONFIG_REFERENCE.md`): name, location, phone, email,
  LinkedIn link, every role with title, company, city and country, start and end month,
  education, certifications, skills grouped by label and languages.
- `my/EVIDENCE.md`: one entry per achievement in the resume, in the entry format of
  `evidence_kit/EVIDENCE_GUIDE.md`, all marked `Status: needs confirmation` for now.
- `my/PROFILE.md`: any persona answers the documents already give.

Then show the applicant one compact summary of what you found, to correct in one pass.

## Step 4: ask only for what is missing
Run `python3 setup.py --status` and work through the gaps. Always check these, because old
resumes often lack or misstate them:
- **LinkedIn profile link** (`linkedin.com/in/...`). Always ask; it is optional.
- **Phone and email** as they want them printed. **Location**: city and country is enough.
- **`career_start`**, the month their career began (YYYY-MM). Total years are computed from it.
- **Role titles exactly as on LinkedIn** and **start and end months** for every role, so the
  two read as one career.
- **3 to 5 leadership strengths**: present-tense traits drawn from how colleagues describe
  them ("Explains numbers plainly to people outside analytics"). If they never led people and
  would rather not have the section, set `"sections": {"leadership_strengths": false}`.
- **An availability line** if they want one under the motivation: notice period, right to work.
- **Spelling default** for ads with no signal. If they do not know, infer it from where they
  apply (UK, Ireland, Australia, New Zealand, India and most of Europe: UK. The US and the
  Philippines: US) and tell them what you chose.
- **Internal codenames** they used at work, with plain replacements (`checks.internal_terms`).

## Step 5: confirm the evidence
Go through the drafted entries in one batch: "Is this number right? Which part was yours and
which the team's? Where could you show it?" Mark each `Status: confirmed` only when the
applicant says the number is right. A tenure figure you compute from dates they confirmed
("since January 2018, so 8+ years") counts as confirmed. State it as a floor ("8+").

Then fill the gaps with the guided interview, role by role: their 3 to 5 proudest results,
each turned into an entry with these questions:
- What was broken or missing before?
- What did you do and what was your part versus the team's?
- How was the result measured? What was the number before and after, over what time?
- Where could you show this in an interview?

Show `evidence_kit/example/EVIDENCE.md` if they want to see the shape. Run
`python3 scripts/build_evidence.py` after each batch. Aim for at least 3 confirmed entries per
recent role and 1 or 2 for older roles. The bank keeps growing with every application.

## Step 6: the persona
Offer two ways: answer the rest of `persona/PERSONA_QUESTIONS.md` now, or let the AI ask the
two or three that matter with each new resume. Write answers to `my/PROFILE.md`.

## Step 7: preferences and what else is ready
Walk through `rules/PREFERENCES.md` in one short list. Ask which to keep. Change switches in
`my/config.json` and note any decision in `my/LEARNINGS.md`. Tell them, in one line each, that
the system also writes cover letters and referral notes (a short note a friend inside the
company forwards to the hiring manager) whenever they want them.

## Step 8: their own V3 and V4 masters
1. Write `my/master_content.json`: a general version of their resume, in the shape of
   `evidence_kit/example/content_example.json`, with `"company": "General"` and `"jd_title"`
   set to the title they are aiming for. Build it from their uploaded resume and the confirmed
   evidence: a pitch, a motivation about what they are looking for, 9 competencies and their
   strongest bullets per role, each citing confirmed evidence.
2. Check it: `python3 scripts/validate.py content my/master_content.json`. Fix every BLOCK.
3. Build the masters: `python3 scripts/make_masters.py`. It writes `my/templates/resume_v3.docx`
   and `my/templates/resume_v4.docx` with their name, contact line, working LinkedIn link,
   roles, education, skills and languages.
4. Ask them to open both in Word, check every detail and pick a default (`"template"` in config).

From now on every resume starts from their masters. Facts change in `my/config.json` (then run
`make_masters.py` again). The look changes in the masters themselves.

## Step 9: the brief and the first resume
Read `rules/HOW_IT_WORKS.md` to them in your own words, in under two minutes. Run
`python3 setup.py --status`: it should say "ready for a first resume" and exit with code 0.
Then ask for a real job ad and run `playbooks/02_resume.md` together, explaining each step.
