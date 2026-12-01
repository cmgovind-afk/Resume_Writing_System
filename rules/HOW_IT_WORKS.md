# HOW_IT_WORKS.md: the two-minute brief

Your AI reads this to you once, at the end of setup.

**What this system does.** For every job ad you give it, it writes a two-page resume aimed at
that one job, from your own evidence, in a tested format that recruiters and applicant
tracking software (ATS: the programs that search resumes for keywords) both read well.

**The one promise.** Nothing is invented. Every number on your resume comes from
`my/EVIDENCE.md` and a script refuses to build the file if a number cannot be traced back to
an entry you confirmed. If a stronger bullet needs a fact you have not given yet, the AI asks.

**Your folder.** Everything personal lives in `my/`:
- `config.json`: your name, contact line, roles, education, skills and switches
- `PROFILE.md`: who you are and where you are going
- `EVIDENCE.md`: your achievements, one entry each, with sources
- `sources/`: old CVs, decks, reports and reviews you dropped in for context
- `LEARNINGS.md`: every correction you make, written down so it sticks
- `templates/`: your own V3 and V4 masters with your details, the starting point of every resume
- `master_content.json`: a general version of your resume, used for the masters
- `JobTracker.xlsx`: your applications
- `applications/`: one folder per company with the job ad, the draft and the files

`my/` is kept out of git, so nothing personal is ever pushed to GitHub by mistake.

**Each new job, in five steps.**
1. You paste the job ad.
2. The AI shows a fit analysis: what the ad asks, your best evidence for each requirement and
   the one theme the hire will be judged on. It asks a few sharp questions.
3. It drafts the resume: motivation first, then the pitch, then the bullets and a script
   checks the draft against the rules.
4. A second, fresh AI session reads it the way the hiring manager would, seeing only the
   resume and the ad and says what is missing. The first AI fixes what the evidence supports.
5. You approve the draft. The script builds the Word file and updates your tracker.

**Also ready when you want them:** a cover letter (`rules/COVER_LETTER.md`) and a referral
note for a friend inside the company (`rules/REFERRAL_NOTE.md`).

**It gets better as you use it.** Every time you correct something ("never call me a
guru", "my title at Acme was Lead"), it goes into `my/LEARNINGS.md` and is read before the
next resume.

**Everything is yours to change.** Rules, templates, the tracker and the scripts all belong to
you now. Change them freely.
