# PROCESS.md: how a run works

The writing rules are in `rules/RULES.md`. This file is the order of operations: what runs,
when to stop and ask and who checks what. It applies whatever AI tool you use.

## 0. Roles

- **The writer** is the AI you are talking to. It reads the job ad, analyzes fit, drafts and
  adjudicates the review. It does the strategy and the prose.
- **The blind reviewer** is a second, fresh AI session acting as the hiring manager. It sees
  ONLY the assembled resume text and the job ad, never the evidence bank or these rules
  (playbook `05_blind_review.md`).
- **The code** (`scripts/`) validates, generates and updates the tracker. Its exit code is final.
- **The applicant** answers questions and approves the draft. Nothing is filed without them.

## 1. Every new job ad

```
1. Save the job ad        my/applications/<Company>/job_ad.txt (paste or download)
2. Read fresh             my/EVIDENCE.md, my/PROFILE.md, my/LEARNINGS.md, my/config.json
3. Fit analysis           shown to the applicant (section 2)
4. Question gate          3 to 7 questions; answers go into EVIDENCE.md / PROFILE.md first
5. Draft                  motivation first, then pitch, competencies, bullet selection
6. Validate               scripts/validate.py content -> must exit 0
7. Blind review           fresh session: resume text + job ad only
8. Adjudicate, one patch  against the evidence the reviewer could not see
9. Show the draft         the applicant approves, or asks for changes
10. Generate              scripts/generate.py -> Word file + tracker row
11. Learn                 any correction the applicant made goes into my/LEARNINGS.md
12. Offer the extras      cover letter (playbook 03), referral note (playbook 04)
```

Files are written last. Nothing lands in `my/applications/` as a finished document before the
applicant approves the draft. content.json may be saved earlier as a working file because the
validator reads it.

## 2. The fit analysis

Shown before any drafting, in this order:

1. **What the job ad asks**: 8 to 12 requirements in the ad's own order of weight.
2. **The one theme** the hire will be judged on and why.
3. **Gap table**: requirement | best evidence ID | strength (strong, partial, none).
   "None" rows are never written around on the page (RULES 9.1). They become questions.
4. **Competency plan**: the 9 phrases, each mapped to an ad line and an evidence ID.
5. **Register**: strategic, technical or mixed (RULES 13).
6. **Spelling**: the variant the ad uses (RULES 10).
7. **Persona gaps**: which questions from `persona/PERSONA_QUESTIONS.md` this role needs and
   `my/PROFILE.md` does not yet answer (location, notice period, right to work).

## 3. The question gate

Ask 3 to 7 questions aimed at the ad's heaviest requirements that the evidence cannot yet
prove. Specific, never open-ended: "Did the pricing model change gross margin and by how
much?" beats "Tell me about pricing". Every answer goes into `my/EVIDENCE.md` as a confirmed
entry and `scripts/build_evidence.py` runs, before the answer appears on any page. If the
applicant does not know, the claim stays out.

## 4. Drafting

- Motivation first, then pitch (RULES 8.1).
- One pitch and motivation pair, not three. Draft three alternatives only when you are
  genuinely torn between two themes, or the blind reviewer's main objection is against the
  motivation (that means the theme was wrong).
- Bullets: pick and order evidence for this ad, strongest first under each role (RULES 5.3).
- Leadership strengths: the standing set from config, changed only with the applicant's agreement.

## 5. The blind review

Assemble the resume as plain text in reading order: job title, pitch, motivation,
competencies, leadership strengths, each role with its bullets, then certifications,
education, skills and languages (a screener sees those too and a reviewer who cannot see a
degree will raise a gap that does not exist). Give it, with the job ad, to a fresh session
using the prompt in `playbooks/05_blind_review.md`.

Never give the reviewer content.json (it carries evidence IDs), the evidence bank, these
rules or your reasoning. Its value is that it knows only what a real hiring manager knows.

**One review, one patch.** The writer adjudicates: the reviewer says the page is silent on
cost control; the writer checks the evidence and either swaps in a stronger bullet or
concludes the ad does not reward it. Either way, tell the applicant what changed and why.
There is no second review round. A reviewer's objection is never a licence to invent (RULES 1)
or to name a gap (RULES 9.1).

## 6. When to stop and ask

- A number, title or date you need is not in the evidence.
- The job ad's top requirement has no evidence at all: say so in the fit analysis and ask
  whether to apply anyway.
- Two facts in the evidence contradict each other.
- A codename appears and you do not know its plain meaning.
- The applicant asks for something that would break RULES section 1.

## 7. Failure modes to avoid

| Failure | What it looks like | The rule |
|---|---|---|
| The fossilized opener | Every pitch starts with the same sentence | Reason the identity fresh per ad (RULES 8.2) |
| The echo | Motivation repeats the pitch's numbers | Motivation first, zero overlap (RULES 8.1, 8.6) |
| The lecture | "This is a people problem before it is a tooling problem" | RULES 8.3 |
| The apology | "While I have not worked in retail..." | RULES 9.1 |
| The trim loop | Cutting good content to hit a soft number | Budgets are ranges; warnings never loop |
| The patch | Editing the .docx by hand | Fix content.json and regenerate (RULES 15) |
| The stale year | "12+ years" when it is now 14 | The validator computes years from config |
| The ghost row | An empty bullet left in the file | generate.py deletes unused slots |
| The borrowed fact | A number from another applicant's example | Only my/EVIDENCE.md counts |

## 8. Working with different AI tools

- **Agent tools with files and a terminal** (Claude Code, Codex, Gemini CLI, Cursor and
  similar): the AI runs the scripts itself. For the blind review, use a sub-agent if the tool
  has one, otherwise ask the applicant to paste the review prompt into a new chat.
- **Chat projects** (Claude Projects, ChatGPT Projects, Gemini Gems and similar): the AI
  cannot run code on the applicant's computer. It writes content.json in full and tells the
  applicant exactly which command to run, then reads back the output the applicant pastes.
  The blind review happens in a new chat outside the project, so it cannot see the evidence.
