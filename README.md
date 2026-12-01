# Resume_Writing_System

An AI-assisted system that writes a tailored, two-page resume for every job ad, from your own
evidence, in a format recruiters and applicant tracking software read well. It works with
whichever AI you use: Claude, ChatGPT, Gemini or an open model.

![How it works](START_HERE.jpg)

## What makes it different

- **Nothing is invented.** Every number on your resume must come from your own evidence bank.
  A script refuses to build the file if it cannot trace a number back to an entry you confirmed.
- **One resume per job ad.** A fit analysis, a few sharp questions, then a draft aimed at the
  one theme the hire will be judged on.
- **A blind hiring-manager review.** A second AI session reads the draft holding only the page
  and the ad and says what is missing.
- **The style is checked by code**, not by hope: banned clichés, verb tense, sentence length,
  em dashes, spelling that matches the job ad (US or UK) and more. More than 2,000 checks run
  on every draft.
- **It learns from you.** Every correction is written to your own `LEARNINGS.md` and read
  before the next resume.
- **Cover letters and referral notes** are ready when you want them.

## Start here

1. **Get your copy.** Click **Code → Download ZIP** (no GitHub account needed) and unzip it,
   or clone it. If you ever put your copy on GitHub, make the repository **private**: your
   evidence is personal. Never fork it to store personal files, because forks of a public
   repository are public.
2. **Install Python 3.9 or later** (python.org) if you do not have it. On Windows, type
   `python` or `py` wherever these files say `python3`.
3. **Connect your AI.**
   - **Agent tools** that can open a folder (Claude Code, Codex, Gemini CLI, Cursor and
     similar): open the folder and say "Set me up". It reads `AGENTS.md` and starts.
   - **Chat projects** (Claude Projects, ChatGPT Projects, Gemini Gems): follow
     `PROJECT_INSTRUCTIONS.md`. It tells you what to paste and which files to upload.
4. **Upload your latest resume** (any format, or a LinkedIn profile PDF). The AI fills in
   everything it can, asks only for what is missing (your LinkedIn link, exact dates, your
   proudest results), then builds **your own V3 and V4 master templates**. About 20 to 30
   minutes, ending with a first resume together.

Want to see it work first? Run `python3 setup.py --example` in a spare copy of the folder,
then `python3 scripts/generate.py evidence_kit/example/content_example.json` to build John
Doe's sample resume.

## What is inside

| Folder | Holds |
|---|---|
| `AGENTS.md` | instructions for any AI (`CLAUDE.md` and `GEMINI.md` point to it) |
| `rules/` | the writing rules, the house style, the process, cover letter and referral note rules |
| `playbooks/` | step-by-step guides the AI follows: setup, resume, cover letter, referral note, blind review, feedback |
| `templates/` | the two resume layouts (V3 default, V4 alternative), the cover letter and a blank job tracker |
| `evidence_kit/` | how to build an evidence bank, a blank template and a full worked example |
| `persona/` | the questions that tell the AI who you are |
| `scripts/` | validate, generate, cover letter, tracker, evidence builder |
| `tests/` | `python3 tests/run_tests.py` runs the whole system on invented applicants |
| `my/` | created at setup: everything personal. Kept out of git |

## Yours to change

Once you have a copy, everything in it is yours: rules, templates, tracker and scripts. Change
whatever suits you. This repository does not take code contributions, but ideas are welcome:
post them in **Discussions** (your AI can draft one for you with `playbooks/06_feedback.md`).

## Privacy

Your personal files stay in `my/` on your own computer. Anything you share with an AI provider
is handled under that provider's terms. Documents from a past employer may be confidential, so
check your employer's rules before sharing them.

Built by Chandramauli Govind. MIT license: see `LICENSE`.
