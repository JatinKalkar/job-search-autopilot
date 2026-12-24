# Scheduled-task prompt template

Paste this as the prompt of a daily scheduled task, replacing everything in square brackets. Keep
it short: the rules live in the skill and the facts live in the profile, so they can change
without editing the task.

---

Run the job-search-autopilot skill for [CANDIDATE NAME], unattended.

- Profile: [WHERE THE PROFILE LIVES, e.g. the Project doc "candidate-profile.md", Google Doc ID ..., or ./profile.local.md]. Read it fully before doing anything else; answer forms only from it, the answer bank and the CV.
- Answer bank: [WHERE IT LIVES, e.g. the Project doc "answer-bank.md"]. Reuse saved answers; put new questions in one question sheet grouped by role, company and place.
- Carry-over list and form drafts: [WHERE THEY LIVE, e.g. the Project docs "job-search-carry-over.md" and "job-application-drafts.md"]. Finish these first.
- Tracker: Google Sheet [SPREADSHEET ID], tab "[TAB NAME]" (sheetId [GID]). Append only.
- Today's targets: [N] international and [N] home-market applications, best fit first.
- Extra for this candidate: [ANY STANDING INSTRUCTION, e.g. "search jobs.workable.com every run", "LinkedIn last", or "none"].

Do the full run from the skill: reply check first, carry-over list, job-alert emails, every planned source group (use today's rotation slice of the master site list), verify, apply with at least three routes before logging Not applied, log, colour, then send the summary notification with the coverage checklist. If you cannot cover a source group, add it to the carry-over list and name it and the reason in the summary. Never send email, create accounts, type passwords or bypass bot checks.

---

## Tips

- Add a standing instruction here only when it is about *this* candidate's routine (an extra
  board, a source to skip). If it is a fact about them (a new screening answer), put it in the
  answer bank instead.
- When the candidate says "from now on always ...", update the profile's run preferences and its
  change log, and only touch this prompt if the instruction is about scheduling.
