# COVER_LETTER.md: the standard

Optional for the applicant, ready when they want it. Written after the resume is approved,
from the same job ad and evidence. Every rule in `rules/RULES.md` applies: evidence only,
banned verbs and words, sentence construction, positive-only framing, spelling follows the
ad, no codenames. Preferences in `rules/PREFERENCES.md` apply too.

Script: `scripts/cover_letter.py check|build my/applications/<Company>/letter.json`.
Template: `templates/cover_letter.docx`. Worked example: `evidence_kit/example/letter_example.json`.

## 1. Voice and tense

- **First person throughout.** "I" for your own decisions, "we" for team outcomes.
- **Past tense for what you did** ("I led", "I designed"). Present only for who you are now,
  your convictions, your availability and the close.
- **Sentences open on "I" and the verb, with the place after it.** "I led the pricing work at
  Northwind", never "At Northwind, I led". Never "I bring a leader who": write "I am a leader who".

## 2. Shape: four paragraphs, never bullets

| Slot | Content | Guide |
|---|---|---|
| Header | company, "Att. [contact or Hiring Team]", date | |
| Headline | your identity plus the verbatim job title: "Data and analytics leader as your new [title]" | about 10 words |
| Greeting | "Dear [first name]," when the ad names a contact, otherwise "Dear Hiring Team," | |
| P1 Introduction | Sentence one names the exact title and the company. Then your overall experience and the core capabilities that match the ad | 50 to 65 |
| P2 Latest role | Your most recent role, boiled down to a few carefully chosen items that matter for THIS role. Name real systems the ad also names. A composure or conviction line may sit here | 110 to 130 |
| P3 Earlier roles | Earlier roles compressed to responsibility, value and what you learned, each linked to the ad, plus any ad skill P2 did not cover | 90 to 110 |
| P4 Company and close | The company, the team and what draws you, with at most two sentences from your research that show homework and cultural fit. Then availability, thanks and "I look forward to hearing from you." | 70 to 90 |
| Sign-off | "Best regards," name, phone, email (from config) | |

**Body (P1 to P4) is 400 words or fewer.** It fits one page. Plain, factual prose. Few
numbers, so the ones that remain stand out.

## 3. The letter and the resume answer different questions

The reader holds both. **No sentence appears in both and no number appears in both** except
your total years. Inside the letter, no number appears twice. Facts may recur, in new words
and at a different altitude: the resume proves scale, the letter proves fit. The script blocks
shared numbers when `"resume_content"` points at the approved content.json.

## 4. Register: confident, respectful, never boastful

- State strengths in first person with conviction: "I am known for explaining numbers plainly
  to people who do not work with data every day."
- State beliefs as convictions: "I believe good analysis starts with how the work is really done."
- Never quote what colleagues say about you, unless the ad asks how others describe you.
- No self-assessment words from RULES 4.1.

## 5. When the title reads below your level

If the duties fit but the title sits below your seniority, say once, positively, why the role
draws you. People choose work for two reasons, so give both: the role uses skills you already
have, AND it gives you room to grow in named areas taken from THIS ad (a new domain, a new
kind of customer, a technology). Name the growth areas as what the role offers, never as
something you lack. Never apologize for seniority and never mention being overqualified.

## 6. Company homework

Before drafting, research the company (a quick web search, or ask the applicant to paste their
careers or values page). Note their values and culture in their own words. Strategy and annual
report material goes in the letter only when the role itself is built on it; otherwise keep it
for interview questions.

Use it in P4 only, in at most two sentences. Pick what is distinctive to this company, never
a line every company could claim. Join the researched fact to how you work: "Courage and
respect are how I already lead", never "Acme names courage as a value and I share it". A
sentence that only tells them about themselves fails RULES 8.3.

Save the notes to `my/applications/<Company>/company_research.md`.

## 7. Drafting and checks

1. One draft, after the resume is approved.
2. `python3 scripts/cover_letter.py check letter.json` exits 0.
3. The name-swap test on P4: replace the company name with a competitor's and it should no
   longer make sense.
4. Show the draft. The applicant approves.
5. `python3 scripts/cover_letter.py build letter.json` writes the Word file.
6. If a job portal wants pasted text, also give the approved text as plain text.
