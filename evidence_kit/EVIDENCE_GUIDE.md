# EVIDENCE_GUIDE.md: how to build your evidence bank

Your evidence bank (`my/EVIDENCE.md`) is the only source of facts for your resume. Every
bullet cites an entry and a script checks that every number on the page appears in the
entries it cites. Most people start with nothing written down. That is normal: this guide
gets you from memories to a bank in an afternoon.

## Three ways in

1. **Drop files into `my/sources/`.** Old CVs, a LinkedIn PDF export, performance reviews,
   project decks, monthly reports, award or thank-you emails, launch notes. The AI reads them
   and drafts entries for you to confirm. Documents from a past employer may be confidential:
   they stay in `my/sources`, never go into git and whether to share them with an AI provider
   is your call under your employer's rules.
2. **The guided interview.** The AI asks, role by role, for your proudest results and turns
   each memory into an entry (below).
3. **Copy the shape** of `evidence_kit/example/EVIDENCE.md`, John Doe's full sample bank.

## From a memory to a bullet

| Step | Example |
|---|---|
| 1. A memory | "I sorted out the messy forecasting in my team." |
| 2. The AI asks | What was broken? How was it measured? What was the number before and after, over what time? Which part was yours and which the team's? Where could you show it? |
| 3. The entry | Forecast preparation took 5 days, now 2. You designed the model, 3 analysts built it. 4 regions, 120 product lines. Source: Q3 review deck. Confirmed. |
| 4. The bullet | Redesigned the regional demand forecast by merging three planning sheets into one model and cut monthly preparation from 5 days to 2. |

## The bullet formula

**Action verb + what you did (X) + how you did it (Y) + measured result (Z).**

- Launched a self-service sales dashboard for 300 area and store managers and lifted weekly
  use from 40% to 85% within two quarters.
- Rebuilt supplier quote approvals with finance and buying around one pricing rulebook and cut
  approval time from 6 days to 1.
- Analyzed claims data across 3 call centers and traced a 15% drop in first contact
  resolution to two handoffs.

## What an entry looks like

```
### FORECAST-12
- Claim: Redesigned the regional demand forecast and cut monthly preparation from 5 days to 2
- My part: Designed the model; a team of 3 analysts built it
- Scope: 4 regions, 120 product lines
- Source: Q3 2024 operations review deck
- Status: confirmed
- Allowed verbs: redesigned, led, cut
- Not allowed: built alone, fully automated
```

The ID is any short code in capitals (letters, digits, hyphens). Only `Claim` and `Status` are
required. Group entries under a heading per role (`## Analytics Manager, Acme (r2)`) so the AI
knows where each one belongs; an optional `- Role: r2` line does the same job. Every field except Source, Status and the verb lists counts as text a number can be
taken from.

## Six rules for a strong entry

1. **One claim per entry**, with an ID the resume can cite.
2. **Every number with its baseline and time frame**: "from 40% to 85% within two quarters",
   never just "85%".
3. **Your part kept apart from the team's.** It decides whether the bullet says "led",
   "designed" or "built" and you will be asked in the interview.
4. **A source you could show**, even if it is only "my 2023 review".
5. **A status.** Only `confirmed` entries reach a resume. Write `needs confirmation` while you
   check a figure.
6. **Allowed verbs**, so the writer cannot overreach.

## Results without a number?

Not every result has one. These still make strong entries:
- **A decision you made** and what it changed ("chose to retire 4 overlapping reports and
  move users to one").
- **A belief you overturned** ("showed that campaign timing, not discount depth, drove repeat
  purchases").
- **A system that outlived you** ("the metric glossary I set up is still the reference").
- **Scale facts**: how many users, stores, countries, products or how much budget it touched.

## Career facts for the pitch

Add a few entries the pitch can cite: tenure in a domain ("retail analytics since 2018"),
tenure leading teams, tools used hands-on and since when, the largest scope you held. The
total years of your career are computed from `career_start` in `my/config.json`. A tenure
figure worked out from dates you confirmed counts as confirmed; write it as a floor ("8+").

After every edit: `python3 scripts/build_evidence.py`.
