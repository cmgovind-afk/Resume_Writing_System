# RULES.md: the writing rulebook

This file is the one authority on how a resume is written. If any other file disagrees with
it, this file wins. Two things outrank it:

1. **The scripts.** `scripts/validate.py` enforces the checkable rules. Its exit code is final.
2. **Your `my/LEARNINGS.md`**, for everything except section 1. When you correct the AI, the
   correction is written there and wins over the defaults below.

Style choices that are a matter of taste (no em dashes, no comma before "and", US or UK
spelling and so on) live in `rules/PREFERENCES.md`, each with an on/off switch.

Cover letters: `rules/COVER_LETTER.md`. Referral notes: `rules/REFERRAL_NOTE.md`.

---

## 1. Evidence integrity (non-negotiable, nothing overrides it)

Only state metrics, tools, outcomes and claims that are in `my/EVIDENCE.md` with
`Status: confirmed`. Every bullet cites the evidence IDs it rests on and every number in
the bullet must appear in the cited entries. The validator blocks anything else.

**Never:**
- invent a metric, team size, percentage, date, duration or tool
- round a number up, or turn "about 30%" into "35%"
- claim a company-wide outcome as your own unless the evidence says you owned it
- turn "contributed to" into "led", or "several regions" into "global"

**What counts as a number.** Every digit counts, years included: "in 2023" needs 2023 in a
cited entry. Number words ("two quarters", "a third") are judged by eye, not by the script.
The total years in the pitch are computed from `career_start` and need no citation. A tenure
figure such as "8+ years in retail" needs an entry that states it.

**When a number would strengthen a bullet but is not in the evidence:** stop and ask the
applicant. Add the confirmed answer to `my/EVIDENCE.md` first, then write the bullet. A draft
may carry `[NEEDS CONFIRMATION]` and the validator will not let that ship.

Why: one invented number, questioned in an interview, destroys trust in everything else on
the page.

### 1.1 Implicit mechanisms: read the meaning, not only the letter

An evidence bank records what someone happened to write down, never everything they did.
Where an entry names an artifact, forum, process or product, you may write the mechanisms
that artifact necessarily carries. A steering forum decides priorities, so it names owners
and next actions. A KPI program means definitions were agreed. An adoption figure means use
was measured. Write those without a separate source line.

What inference never permits:
- **any number**, percentage, currency figure, headcount, date or duration
- **a named tool or vendor** the applicant did not use
- **a different outcome**, or an outcome where the evidence records none
- **a cause, motive or characterization** the evidence does not state. The evidence says a
  product was retired; it does not say it was failing. The page may write THAT, never an
  invented WHY.

The test: would the applicant read the line and say "yes, obviously", or would they have to
stop and check? The first ships. The second is extrapolation and does not.

---

## 2. Static facts come from config

Name, contact line, role titles, companies, dates, education, certifications, skills and
languages come from `my/config.json` and are written by `scripts/generate.py`. Never retype
them in a draft, never change them per application, never "improve" a past job title. If a
title or date looks wrong, ask the applicant and fix it in config.

---

## 3. Verbs

### 3.1 Banned: writing-process verbs
drafted, authored, wrote, rewrote, edited, proofread, summarized, paraphrased, brainstormed,
ideated, translated, localized, synthesized, formatted, outlined (as a description of your
own work product, these read as clerical).

### 3.2 Banned: inflation verbs (never, not even once)
spearheaded, orchestrated, championed, revolutionized, catalyzed, pioneered, galvanized,
synergized, ideated, conceptualized, evangelized, actualized

### 3.3 Overused verbs: once per resume at most
leveraged, transformed, elevated, harnessed, amplified, bolstered, mobilized, propelled,
fostered, cultivated, streamlined, empowered, unlocked, positioned. Use one only when no
plain verb fits and pair it with a specific outcome.

### 3.4 Use freely
**Delivery:** built, developed, delivered, launched, designed, implemented, integrated,
automated, deployed, migrated, scaled, improved, consolidated, standardized
**Analysis:** analyzed, assessed, evaluated, audited, investigated, quantified, forecasted,
reconciled, modeled, tested, validated
**Leadership:** led, directed, managed (with scope), established, introduced, restructured,
rebuilt, coordinated, defined, oversaw, trained, mentored, coached, owned, agreed, negotiated

---

## 4. Banned language

### 4.1 Hype and self-assessment
results-driven, synergy, thought leader, passionate, dynamic, fast-paced, hard-working,
detail-oriented, team player, go-getter, self-starter, innovative (about yourself),
strategic thinker (about yourself), visionary, expert (without evidence), guru, ninja,
wizard, rockstar, proven track record. The bullets are the proof.

### 4.2 AI slop: replace with the specific thing

| Banned | Write instead |
|---|---|
| cross-functional collaboration | name the actual teams |
| drove strategic initiatives | name the initiative and its outcome |
| leveraged data to inform decisions | name the data, the decision and the result |
| actionable insights | name the insight and what changed |
| innovative solutions | name the solution |
| best-in-class | delete |
| stakeholder management | name who, what artifact, what decision |
| value-add | name and quantify the value |
| move the needle | delete |
| deep dive | analyzed, investigated, audited |
| significant impact | quantify it |
| robust, seamless, holistic, dynamic environment | delete |

### 4.3 Your own banned words
`my/config.json` → `checks.banned_words`. The default set bans every form of "challenge",
which reads as confrontational in many workplaces. Use partnered with, worked with or agreed
with instead.

---

## 5. Structure

### 5.1 The bullet formula
Every bullet: **Action verb + what you did (X) + how you did it (Y) + measured result (Z).**

> Redesigned the regional demand forecast by merging three planning sheets into one model
> and cut monthly preparation from 5 days to 2.

No paragraphs. No "I" or "my" in bullets. No adjective in front of an outcome. Numbers as
early as possible.

### 5.2 Tense
- Every role bullet is **past tense**, the current role included.
- The **pitch** is past tense too, after the identity phrase: "Owned the analytics function",
  never "Owns" or "is leading". Present tense reads like a job description someone else wrote.
- **Leadership strengths** are present tense: they are portable traits ("Builds trust in numbers").
- The **motivation** is the one place for present tense, because it describes how you work
  now and what you would do next (section 8.4).

### 5.3 Bullet order
The first bullet under every role is the strongest one **for this job ad**, with its scale or
number in the first ten words. A recruiter reads the title, the company and that first line,
then decides. The rest follow in falling relevance.

### 5.4 How many bullets
Set per role in `my/config.json` (defaults: most recent role 3 to 6, the next 2 to 4, older
roles 1 to 3). If a role has less evidence than its minimum, lower the minimum rather than
write a thin bullet. Older roles are not trimmed automatically: a strong, relevant old bullet keeps
its full length.

---

## 6. Sentence construction

### 6.1 Verb first
Every bullet and every pitch sentence begins with the verb (or, in the pitch's first
sentence, the identity phrase). Never open with "At Acme,", "Across 5 regions," or "In Q3,".
The one exception is the motivation's first sentence, which may open on the company.

### 6.2 Conjunctions carry the load
Join clauses with a conjunction that states the relationship: and, while, which, that, so,
because, after, before, by, until. Punctuation only separates two facts; a conjunction
explains how they connect and that is what makes an outcome credible.

- At most one comma per bullet (switchable). Zero beats one where the sentence still reads well.
- A comma followed by a dangling "-ing" afterthought is banned outright. It is the single most
  common AI fingerprint.
  > BAD: Built the sales dashboard for 300 managers, improving weekly use to 85%.
  > GOOD: Built the sales dashboard for 300 managers and lifted weekly use to 85%.

### 6.3 Sentence shapes: rotate them
1. Relative clause: "Built the model **that** flagged 150 at-risk accounts."
2. Two owned actions joined: "Agreed 40 KPI definitions **and** published one metric glossary."
3. Context inside the sentence, never at the start: "Migrated 120 reports **while** keeping
   every weekly deadline."
4. Short declarative: one act, one number, full stop. Keep one or two of these per resume.

Uniform bullet length is itself an AI fingerprint. A 12-word bullet beside a 22-word bullet
is a feature.

### 6.4 Length and actors
- Target 12 to 25 words per sentence in the pitch, motivation and cover letter. Up to 30 is
  allowed when a conjunction carries a relationship a split would lose. Over 30 is blocked.
- Two actors per sentence at most: you plus one other (a team, a partner, a system).
- Four uses of "and" in one sentence are blocked, three draw a warning.
- No chains of three or more "-ing" verbs.

### 6.5 Plain symbols
No arrows, check marks or emoji in the text. Write "from 80% to 87%", never "80%→87%".

---

## 7. The "I was actually there" test

Before keeping any bullet, ask: could an AI have written this without being given these
specific details? If yes, add at least one of: a named tool or system, a real number, a named
project or group, a time frame, or a decision or trade-off you made. A genuine choice is the
strongest marker, because nobody can invent one convincingly.

---

## 8. The two opening paragraphs: pitch and motivation

They answer different questions and must never blur into one block.

- **Pitch: what am I.** Standing, scale, track record.
- **Motivation: what would I do here.** One theme from this job ad, proven with evidence.

### 8.1 Order: motivation first
Write the motivation **first**, so it gets first claim on the strongest evidence. Build the
pitch afterward from what is left. Writing the pitch first lets it take the best material and
leaves the motivation repeating it.

1. **Rank the job ad.** Find the single theme the hire will be judged on. Not the longest
   section, the one that decides success.
2. **Pick 2 or 3 pieces of evidence** that prove capability on that theme. If the bank has
   nothing on it, take the second theme rather than writing a thin claim.
3. **Draft the motivation.**
4. **Draft the pitch** from 2 or 3 axes the motivation did not use.
5. **Run the mechanical check** (8.7).

### 8.2 Pitch rules
- **Opens with a professional identity**, reasoned fresh for each job ad: "Senior Finance
  Leader with 15+ years...". Never a number first, never an "-ing" verb, never "Over a
  decade...", never the verbatim job title (that sits in the title line above it).
- **Total years** are the qualifier right after the identity. The validator computes them
  from `career_start` in config, so the figure is never stale.
- **Fragment style.** No "I", no "my", no name. Past-tense verbs.
- **The forwardable line.** The next sentence is the one a recruiter would repeat to the
  hiring manager: the job ad's top 3 or 4 requirements, each stated as a tenure or scale fact
  the evidence supports. Pattern: "Retail analytics for 8+ years, 6+ years leading teams,
  hands-on SQL throughout." A requirement the evidence cannot support is left out, silently.
- **Axes to choose from** (2 or 3, none used by the motivation): seniority, portfolio or
  product scale, leadership breadth, delivery record, stakeholder level, domain depth,
  hands-on technical depth.
- **Repeating a bullet's number in the pitch is fine.** The ban on overlap is between the pitch
  and the motivation only (8.6). With a small evidence bank, prefer the pitch's scale facts
  (years, scope, users) and leave outcome figures to the bullets where you can.
- **Essence over inventory.** Write people leadership as "led business and technology
  teams", never a headcount (switchable). Name a product by what it did for its users. Leave
  details for the interview on purpose.
- Aim for at least two impact figures (outcomes, never team sizes) for the recruiter to pick from.

### 8.3 Opening sentence of the motivation
**One sentence, 25 words at most**, then straight to "I". It names the essence of the role
or the company's situation, never an inventory of the job ad.

**Never explain their job to them.** Banned shapes: "X before it is Y", "this is not really a
tooling problem", "the real challenge here is", "what this team needs is", "your team
must". They know their problem. Naming what you see is fine ("which makes analytics a shared
language"); ranking it against their framing is arrogance.

### 8.4 Motivation rules
- **First person throughout.** Never your own name in the third person.
- **About this job and this company**: the work the role does and how you would do it there.
  Name the company once or twice where it falls naturally. Never praise it, never describe its
  strategy back to it.
- **Present frame, past proof.** The frame is present ("I hold that", "I start from", "I
  would"), the evidence inside it is past ("I built", "I led"). A motivation with no present-
  tense verb has no point of view, however many facts it carries.
- **One belief sentence.** "I hold that a number earns trust when its users helped define it"
  is the sentence a hiring manager quotes back. It is a way of working, never a doctrine:
  if a reader can picture a situation where it would make you wrong, leave room for context.
- **Close with a first action** aimed at understanding their world, never an agenda imposed
  on it and never a summary of the paragraph.

### 8.5 Banned openers and closers
Openers: "I am highly motivated for this role", "I am excited by", "I am drawn to", "I am
passionate about", any sentence describing what the company does, any restatement of the
job ad. Declared enthusiasm is discounted by every reader because every applicant claims it.

Closers: "What this taught me is...", "That is the mindset I would bring...", "It is that
combination of X and Y..." and any final sentence already said above it.

### 8.6 Zero overlap
No number, achievement, place name or phrase appears in both paragraphs. The total-years
anchor is the only exception. The company name appears at most twice across both.

### 8.7 Mechanical check (all must pass before showing a draft)
1. Both paragraphs inside their word ranges (config `budgets`) and the pair inside the combined range.
2. The motivation fails the name-swap test: replace the company name with a competitor's and
   it no longer makes sense.
3. Zero overlap (8.6).
4. Pitch has no "I"; motivation is first person throughout.
5. The first evidence sentence of the motivation carries a number or an action you took.
6. The motivation carries exactly one theme.
7. No sentence could have been written by someone who had only read the job ad.
8. The last sentence is not a summary.
9. Spelling follows the job ad (section 10).
10. No gap, limitation or put-down anywhere (section 9).

The validator checks 1, 4, 9, 10 and the opener rules. The rest are judged by the writer
before the draft is shown.

### 8.8 Read it as the hiring manager will hear it
For every motivation sentence, write one line to yourself: "a hiring manager in this role
concludes that this person will...". If the conclusion is off-register, rewrite.
- **Consulting and advisory:** client first, diagnoses before prescribing.
- **Product:** users and outcomes.
- **Leadership:** the team and the trade-offs.
- **Individual contributor:** craft.
A sentence that describes doing the same thing to every client or team, whatever their
context, fails in every register.

---

## 9. Positive-only framing

### 9.1 Never name a gap
Banned everywhere: "I have never...", "While I have not worked in...", "no direct experience
in", "limited exposure to", "outside my background", "I am not a..." and any clause whose
only job is to pre-empt an objection. A gap named on paper becomes a screening filter. The
same gap raised in an interview is a conversation the applicant controls. Silence about what
is absent, never a claim about it: section 1 still binds.

### 9.2 Never build a strength by putting something down
Banned shapes: "X, not Y", "more than just", "rather than", "instead of", "unlike",
"beyond basic", "where others" and any knock at a discipline, tool or way of working
("reports nobody opens", "the old way", "order-taking"). Disparagement reads as arrogance and
hiring managers screen out arrogant candidates first. State the strength on its own.

A measured before-and-after on the applicant's own work is fine: "cut preparation from 5
days to 2" is evidence, not a put-down.

---

## 10. Spelling follows the job ad

The resume uses the spelling variant of the job ad it answers, without asking:

| The job ad writes | The resume uses |
|---|---|
| organisation, optimise, programme, behaviour | UK spelling throughout |
| organization, optimize, program, behavior | US spelling throughout |
| a mix, or no signal | `checks.spelling_default` in config |

Set `"spelling"` in content.json and point `"jd_file"` at the saved job ad: the validator
detects the ad's variant, blocks a mismatch and blocks any word from the other variant.
Proper nouns keep their own spelling ("Centre of Excellence") and are listed in
`"allow_spelling"`. The job title is copied verbatim, whatever its spelling.

---

## 11. No internal jargon

Use words an outsider in your field would know. Internal project names, team
nicknames and product codenames mean nothing to an outside recruiter or an applicant tracking
system (ATS: the software that searches resumes for keywords). **Write the function, not the
codename**: "customer onboarding platform", never "Project Atlas".

Record each codename and its plain replacement in `checks.internal_terms` in config and the
validator blocks the codename. Never guess what a codename stands for: ask.

---

## 12. Found, understood, forwarded

A resume passes three rounds with a recruiter.

1. **Found.** The recruiter searches the job title and 3 or 4 must-have terms. A resume
   without the exact words is never returned. List the ad's 3 to 5 must-haves in
   `"must_haves"`; each must appear verbatim wherever the evidence supports it. A term the
   evidence cannot support is left out, never replaced by a near synonym.
2. **Understood.** Titles, companies and the first bullet under each role (5.3).
3. **Forwarded.** The recruiter sells the applicant to the hiring manager in one sentence. The
   pitch's forwardable line (8.2) writes that sentence for her.

Copying the job ad's exact words for titles, tools and disciplines is not an AI fingerprint.
Copying its sentence shapes is.

---

## 13. Register follows the job ad

- **Strategic ad** (direction, people, business value, few tool names): business language in
  the pitch, motivation and competencies. Tools stay in the skills block.
- **Technical ad** (named tools, hands-on build): name the tools in competencies and bullets,
  within the evidence.
- **Mixed ad:** business language in the pitch and motivation, tools in the competencies and
  the bullets that answer the ad's tool lines.

---

## 14. Word budgets

Set in `my/config.json` → `budgets`. Defaults, tuned for two A4 or Letter pages on V3 and V4:

| Item | Default |
|---|---|
| Pitch | 80 to 120 words |
| Motivation | 110 to 150 words |
| Pitch and motivation together | 190 to 270 words |
| Whole document | 740 to 920 words (below 740 warns, above 920 blocks) |
| Core competencies | up to 9, each 30 characters and 8 words at most |
| Leadership strengths | up to 5, each 24 words at most |
| Bullet length | per role in config: 24 / 22 / 20 words by default |

Going a little over a soft target is fine. Never trim real content just to chase a number.

**A short page is fine.** Below the document floor the validator only warns. A short career or
a young evidence bank gives a shorter page and that beats padding. Ask the applicant whether
more evidence exists; never stretch bullets or invent to fill space.

---

## 15. Generation rules

- **Approval before files.** The applicant approves the draft before any Word file is made.
- **Copy and replace only.** `generate.py` copies the template and replaces text. Never
  rebuild the template, never copy an earlier tailored resume as the base.
- **Never patch a generated file.** If a count is wrong, fix content.json and regenerate.
  Editing a .docx by hand breaks it in ways no check sees.
- **No empty bullet rows.** Unused slots are deleted, never blanked. ATS software reads empty
  bullets as broken formatting.
- **No sample content ships.** The validator blocks John Doe's name, address and companies in
  anyone else's resume.

---

## 16. What the code checks and what you judge

**Code (`scripts/validate.py`):** word budgets, opener rules, years, first person, verb
tense, banned verbs and words, slop, hype, em dashes, semicolons, comma before "and", "-ing"
afterthoughts, sentence length, gaps, put-downs, spelling variant, codenames, headcount,
must-haves, evidence IDs, confirmation status and every number.

**Judgment (the writer and the blind reviewer):** the theme choice, zero overlap, the
name-swap test, the "I was actually there" test, register, the hiring-manager reading,
sentence-shape rotation and whether the close summarizes.

Warnings are for a human eye. Never loop on them.
