# CONFIG_REFERENCE.md: every key in my/config.json

Full worked example: `evidence_kit/example/config.json`. After any change, run
`python3 scripts/make_masters.py` so your V3 and V4 masters in `my/templates/` match. Only `name`, `contact`,
`career_start` and `roles` are needed for a first resume. Everything else has a default.
The scripts accept a few common variations (noted below), so a small format slip will not
break anything.

| Key | What to write | Example |
|---|---|---|
| `name` | Your name as it should appear on the resume | `"Jane Smith"` |
| `contact.location` | City and country is enough. A street address is optional | `"Leeds, United Kingdom"` |
| `contact.phone` | Written the way you want it read, with country code | `"+44 7700 900123"` |
| `contact.email` | | `"jane@example.com"` |
| `contact.linkedin` | Optional. Without https:// | `"linkedin.com/in/janesmith"` |
| `career_start` | Year and month your career began, YYYY-MM. Your total years are computed from it | `"2013-09"` |
| `template` | `"resume_v3.docx"` (default) or `"resume_v4.docx"` | |
| `roles` | Most recent first, any number. See below | |
| `leadership_strengths` | 3 to 5 present-tense traits, 24 words at most, no "I" | `["Builds trust in numbers by agreeing definitions with the people who use them"]` |
| `certifications` | A list of lines | `["PRINCE2 Foundation"]` |
| `education` | A list of `{"degree", "years"}`. A separate `"school"` key is also accepted | `[{"degree": "BSc Economics, Example University", "years": "2009 - 2012"}]` |
| `skills` | A list of `{"label", "items"}`. Also accepted: `{"Label": ["a", "b"]}` or a flat list | `[{"label": "Data", "items": "SQL, Power BI"}]` |
| `languages` | One line, or a list | `"English (Native), French (Fluent)"` |
| `availability_note` | Optional italic line under the motivation: notice period, right to work | `"Available with one month's notice. Full right to work in the UK."` |
| `sections` | Switch sections off with `false`: `leadership_strengths`, `certifications`, `education`, `skills`, `languages` | `{"leadership_strengths": false}` |
| `section_titles` | Rename a heading | `{"Technical Skills": "Skills"}` |
| `budgets` | Word ranges (see `rules/RULES.md` section 14). Change only if you know why | `{"pitch": [80, 120]}` |
| `checks` | Style switches (see `rules/PREFERENCES.md`) | |

## A role

```json
{"id": "r1", "title": "Customer Insights Manager", "company": "Bluebird Fashion",
 "location": "Leeds, UK", "start": "May 2021", "end": "Present",
 "bullets": [3, 6], "max_words": 24}
```

- `id`: r1, r2, r3 in order. content.json uses these ids for bullets.
- `title`: exactly as on your LinkedIn profile, so the two read as one career.
- `start` and `end`: "May 2021" style. "2021-05" and "present" are converted for you.
- `bullets` and `max_words` are optional. Defaults: most recent role 3 to 6 bullets of up to
  24 words, the next 2 to 4 of up to 22, older roles 1 to 3 of up to 20. If a role has less
  evidence than its minimum, lower the minimum here rather than writing a thin bullet.

## checks

| Key | Default | Meaning |
|---|---|---|
| `spelling_default` | `"US"` | Used when a job ad shows no spelling signal. Choose `"UK"` if you mostly apply in the UK, Ireland, Australia, New Zealand, India or most of Europe |
| `no_em_dash`, `no_semicolon`, `no_comma_before_and` | `true` | House style, see PREFERENCES.md |
| `bullet_comma_cap` | `1` | Commas allowed per bullet; `-1` for no cap |
| `years_in_pitch` | `true` | The pitch must state your total years |
| `no_headcount_in_summary` | `true` | No team sizes in the pitch or motivation |
| `banned_words` | `[]` | Words you never want. They are **added** to the built-in list (every form of "challenge") |
| `allow_words` | `[]` | Built-in banned words you want to allow again, e.g. `["challenge"]` |
| `internal_terms` | `{}` | Codenames and their plain replacements: `{"Project Atlas": "customer data platform"}` |
