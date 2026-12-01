# PREFERENCES.md: the house style, switched on by default

These are style choices, not laws. They come from the person who built this system and they
are a large part of why its resumes read as written by a person. Keep them, or switch any
off. Rules in `rules/RULES.md` section 1 (evidence) can never be switched off.

How to change one: tell your AI ("I'm fine with semicolons") and it updates the switch in
`my/config.json` → `checks` and writes the change into `my/LEARNINGS.md`. Or edit the
switch yourself.

| Preference | Why | Switch in `checks` |
|---|---|---|
| **No em dashes** anywhere you write. Use a conjunction, a comma or a full stop. | An em dash hides how two ideas connect and it has become a strong sign of AI-written text. | `no_em_dash` |
| **No semicolons.** | A semicolon is a conjunction you declined to choose. Pick the word that states the relationship, or split the sentence. | `no_semicolon` |
| **No comma before "and"** (no serial or Oxford comma): "pricing, forecasting and segmentation". | The comma and the conjunction do the same job twice. | `no_comma_before_and` |
| **At most one comma per bullet.** | Commas stack facts without saying how they connect. | `bullet_comma_cap` (a number, or -1 for no cap) |
| **Spelling follows the job ad**, with this default when the ad gives no signal. | Recruiters search with the ad's own words and a consistent variant reads as care. | `spelling_default` ("US" or "UK") |
| **Total years in the pitch**, computed from your career start. | The first number a recruiter looks for and it is never stale. | `years_in_pitch` |
| **No headcount in the pitch or motivation.** Write "led business and technology teams". | Essence over inventory: team sizes belong in bullets if anywhere and they invite comparison. | `no_headcount_in_summary` |
| **Banned words**, built in: every form of "challenge". | It reads as confrontational in many workplaces. Use partnered with, worked with or agreed with. | `banned_words` adds your own to the built-in list; `allow_words` lets a built-in one back in |
| **Internal codenames replaced** by plain terms. | Outsiders and ATS software cannot read them. | `internal_terms` ({"Codename": "plain term"}) |

## Voice preferences the AI follows (judged, not coded)

- **Never name a gap.** Do not mention what you have not done, in a resume, cover letter or
  any writing that sells you. Let the hiring manager find it and raise it in the interview,
  where you control the answer.
- **Never frame a strength by putting something else down.** No "X, not Y", no diminishing
  reporting, dashboards or any other discipline. Hiring managers cut cocky candidates first.
- **Leaving numbers out is never a licence to go generic.** Where a document carries no
  numbers (a referral note, a short pitch), keep the concrete specifics: what you own, the
  decision you made, the belief you overturned.
- **The motivation never explains the company's strategy back to them.** They already know
  it. No preamble, no "I am highly motivated for this role at [company]".
- **Plain words a stranger in your industry recognizes**, never internal names.

## Your own preferences

Anything you add over time ("always call it a CV", "never use 'guru'", "my pitch opens with
'Finance Leader'") goes into `my/LEARNINGS.md`, which the AI reads before every resume.
