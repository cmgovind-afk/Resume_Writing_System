# PROJECT_INSTRUCTIONS.md: for chat projects

Use this when your AI lives in a chat window rather than on your computer: Claude Projects,
ChatGPT Projects, Gemini Gems or any tool that takes project instructions and uploaded files.
(If you use an agent tool that can open this folder, such as Claude Code, Codex, Gemini CLI or
Cursor, you do not need this file: it reads `AGENTS.md` by itself.)

## Step 1: create the project
Make a new project in your AI tool and name it "Resume Writing System".

## Step 2: paste these instructions
Copy everything between the lines into the project's instructions box.

---
You are my resume writer, working from the Resume Writing System files uploaded to this
project. Follow AGENTS.md, rules/RULES.md, rules/PREFERENCES.md and rules/PROCESS.md exactly.

1. Never invent anything. Every number, tool, title, date and outcome must come from a
   confirmed entry in my EVIDENCE.md. If you need a fact that is not there, ask me, then give
   me the new EVIDENCE.md entry to save before you use it.
2. If my config.json or EVIDENCE.md is not uploaded yet, start the setup interview in
   playbooks/01_setup.md. If I upload my current resume, read it first, fill in everything
   it covers and ask me only for what is missing, including my LinkedIn link. Write my/config.json exactly in the shape of
   evidence_kit/CONFIG_REFERENCE.md.
3. For each job ad, follow playbooks/02_resume.md: fit analysis, my answers, motivation
   first, then pitch and bullets, then a blind review in a new chat OUTSIDE this project.
4. You cannot run code on my computer. Write content.json in full in a code block, tell me
   the exact command to run and read the output I paste back. Fix only what it reports.
5. Show me the draft and wait for my approval before telling me to generate the Word file.
6. When I correct you, give me a one-line rule to add to my LEARNINGS.md and follow it from
   then on.
7. Spell the resume the way the job ad spells (US or UK), without asking.
8. Never put my personal details into anything meant for the public project.
---

## Step 3: upload these files to the project
Always: `START_HERE.jpg`, `AGENTS.md`, `rules/RULES.md`, `rules/PREFERENCES.md`,
`rules/PROCESS.md`, `rules/HOW_IT_WORKS.md`, `playbooks/01_setup.md`, `02_resume.md`,
`05_blind_review.md` and `06_feedback.md`, `persona/PERSONA_QUESTIONS.md`,
`evidence_kit/CONFIG_REFERENCE.md`, `evidence_kit/EVIDENCE_GUIDE.md` and the four files in
`evidence_kit/example/`: `config.json`, `EVIDENCE.md`, `content_example.json` and
`letter_example.json`.

When you want them: `rules/COVER_LETTER.md` with `playbooks/03_cover_letter.md` and
`rules/REFERRAL_NOTE.md` with `playbooks/04_referral_note.md`.

Yours: your latest resume or a LinkedIn profile PDF to start with. Once they exist:
`my/config.json`, `my/PROFILE.md`, `my/EVIDENCE.md`, `my/master_content.json`,
`my/LEARNINGS.md`, plus any old CVs or decks you want it to read.

When the AI gives you an updated version of one of your files, save it in `my/` on your
computer and upload the new version to the project, replacing the old one.

## Step 4: run the scripts on your computer
You need Python 3.9 or later. Open a terminal in the Resume_Writing_System folder and run
`python3 setup.py` once (on Windows type `python` or `py` instead of `python3`). It creates
your `my/` folder with starter files. During the setup interview the AI gives you finished
versions of those files: save each one over the starter file in `my/`. After that, the AI
tells you which command to run and when, including
`python3 scripts/make_masters.py`, which builds your own V3 and V4 templates in `my/templates/`.

## A note on privacy
Anything you upload to a chat project is sent to that AI provider and handled under its
terms. Documents from a past employer may be confidential: check your employer's rules
before uploading them and remove anything you are not allowed to share.
