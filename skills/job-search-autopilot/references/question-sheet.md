# Question sheet and answer bank

Two halves of one habit: ask the candidate everything in **one** message, grouped by role, then
remember the replies so no question is ever asked twice.

- **Question sheet:** the message that shows every form question under each role.
- **Answer bank:** the candidate's private file of saved answers (`templates/answer-bank.md`).

## 1. Collect before you ask

1. Load the answer bank with the profile. If there is none, create it from the template, in the
   same private place as the profile.
2. Shortlist the openings that passed verification. Open each application form in **its own tab**
   and list every question on it before typing anything. On a single-page form, this
   `javascript_tool` snippet lists the labels:

   ```js
   [...document.querySelectorAll('form label, form legend')]
     .map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean).join('\n')
   ```

3. Multi-step forms and recruiter chats show questions one step at a time. Go as far as saved
   answers allow, without submitting, and mark the role "more questions may follow".
4. Look up each question in the bank by meaning, not exact wording ("Current salary" = "What is
   your current CTC?"). Check `Applies to` before reusing an answer: one given for one company or
   country is not an answer for another.
5. Forms with no open questions don't wait for the sheet. Apply to those straight away.

## 2. Show all the questions at once

Send one message covering every role that is waiting. Don't ask one question at a time, and don't
use a multiple-choice card that only holds a few questions. Every role gets its own block headed by
role, company and place, and lists **all** of that form's questions, including the ones already
answered, so the candidate can correct them. Put the ones that need an answer first.

```
3 applications are waiting. Reply with the codes, e.g. "A1 Yes, A2 5 years, B1 ok".

### A. Content Lead at Acme Studios, based in Lisbon, Portugal (on-site)
Posting: <link>   Closes: <date or not stated>   Also needed from you: attach the CV

| # | Question on the form | Answer |
|---|---|---|
| A1 | Are you comfortable with a six-day week? (Yes / No) * | **Needs your answer** |
| A2 | What makes a strong brand? * | **Draft, please approve:** "A clear promise, kept consistently..." |
| A3 | Expected salary * | EUR 58,000 a year (saved) |
| A4 | Portfolio link | https://example.com/portfolio (saved) |

### B. Creative Producer at Northwind, based in Dubai, UAE (hybrid)
...

After filling, should I submit? Reply "submit all", "submit A" or "I'll review first".
```

- `*` marks a required question. Show the options exactly as the form lists them.
- If the same question appears under several roles, show it under each, but ask once: "same as A1".
- Three kinds of answer, always labelled: **saved** (profile, bank or CV), **draft** (opinion or
  motivation questions written from CV facts, for approval) and **needs your answer** (a fact
  nobody has stated). Never put a guessed fact in the draft column.
- Flag anything that hurts the application in one line above the table, for example "asks for 10+
  years; you have 8".
- If the list is long, keep it in one message anyway, best-fit role first.

**Unattended run:** don't wait. Put the full sheet in the final reply, add the open questions to
the bank's "Waiting for an answer" table, log each role as In progress, and say in the notification
how many questions are open for which roles.

## 3. When the candidate replies

Do these in order, in the same turn:

1. **Match** each reply to its question. If one is unclear, ask about that one only and carry on
   with the rest.
2. **Save first.** Write the answers to the bank before touching the forms, so they survive if the
   browser fails:
   - new question: add a row with source `stated` and today's date;
   - same question, new wording: add the wording to "Also asked as";
   - changed answer: replace the old one, update the date, and tell the candidate old -> new;
   - remove the question from "Waiting for an answer".
3. **Scope it.** Use `any` for a fact about the person, a country for pay or work permits, and the
   company name for anything tied to one employer (relatives there, "why us", its six-day week).
   When unsure, use the company name. A narrow answer can be widened later; a wrong wide one gets
   typed into other forms.
4. **Fill** every form that was waiting on those answers, not just the one being discussed. If a tab
   is gone, reopen the link and refill it from its draft and the bank
   (`references/unfinished-work.md`).
5. **Submit** only the roles the candidate said to submit. Otherwise leave the form open.
6. **Confirm** in one short list: what was saved, which forms are filled or submitted, and what is
   still open.

Drafted answers go into the bank only once the candidate approves them.

## 4. What the bank must never hold

- Passwords, one-time codes, card or bank numbers, or government ID numbers.
- Date of birth, health, religion, caste or similar details, unless the candidate explicitly asks
  for that answer to be saved.
- Guesses. Every row has a source: `stated`, `cv` or `profile`.

Answers are saved in the **bank**, never in this skill's own files. The skill is shared, possibly in
a public repository, and holds nothing about any one person. If the bank can't be written in this
session, show the new rows in the reply so the candidate can paste them in, and say they weren't
saved.
