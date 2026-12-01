# Playbook 05: the blind hiring-manager review

A second AI session reads the draft the way the hiring manager will: holding only the page
and the job ad. A real hiring manager never sees your evidence bank, so the reviewer must not
either. Its objections then come from what is missing on the page, which is the whole value.

## How to run it

- **Agent tools with sub-agents** (Claude Code, Codex and similar): start a fresh sub-agent with
  only the prompt below, the assembled resume text and the job ad. No file access needed.
- **Anything else:** ask the applicant to open a **new chat outside the project** (a chat
  inside the project can see the evidence files, which breaks the blind review), paste the
  prompt below, then paste the resume text and the job ad you give them. They bring the
  answer back.

## What to give the reviewer

1. The resume as **plain text** in reading order: job title, pitch, motivation, competencies,
   leadership strengths, each role (title, company, dates) with its bullets, then
   certifications, education, skills, languages.
2. The job ad text.

Never: content.json (it carries evidence IDs), EVIDENCE.md, the rules, your fit analysis or
your reasoning.

## The prompt (copy exactly)

```
You are the hiring manager for the job ad below. You are reading an applicant's resume for the
first time, exactly as you would in real life: you have only the resume and your own ad.
Reply in at most 600 words, with these five parts:

1. Verdict: interview, borderline or pass and the one sentence that decides it.
2. Objections, ranked by what would stop you at the screening stage.
3. What your ad asks for that the page does not answer.
4. What is on the page but earning its space poorly. The page has a fixed word budget, so a
   weak bullet costs as much as a missing one.
5. For each sentence of the motivation paragraph (the second paragraph of the summary): what
   it tells you about how this person would behave in the job. Flag any sentence that reads
   like a fixed agenda or a lecture.

No strategy advice and no rewritten resume. Just your honest reading.

JOB AD:
[paste]

RESUME:
[paste]
```

## After the review (the writer)
Adjudicate every point against the evidence the reviewer could not see. For each one: swap in
stronger evidence, cut a weak line, or conclude the ad does not reward it. Patch content.json
once, validate again, then tell the applicant in two or three lines what changed and why.
There is no second review round. Never invent to answer an objection and never answer one by
naming a gap.
