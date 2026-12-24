# First-run setup

Do this once per candidate, with the candidate present. It takes 10–20 minutes and saves hours of
wrong guesses later. In an unattended run with no profile, don't improvise: send a notification
saying setup is needed and stop.

## 1. Build the profile

1. Ask for the CV (an attachment, a Drive file, or a portal link). Read it fully. No CV yet? Ask
   about work, study, volunteering and skills, fill the profile from the answers, and offer to
   draft a CV from them.
2. Copy `templates/candidate-profile.md` and pre-fill everything the CV states plainly: titles,
   years, employers, tools, education, links.
3. Ask only for what the CV can't tell you, in one short batch where possible:
   - target titles and the ones to avoid;
   - cities, regions, remote and relocation preferences;
   - current pay, expected pay, pay floor, notice period ("not working at the moment" and "first
     job" are fine answers: record them, and never invent a current pay);
   - on-site, hybrid or remote, and any licence or registration the work needs (nursing, teaching,
     driving, trades);
   - work authorisation for each target region;
   - answers to recurring screening questions (years in key skills, languages);
   - things they do **not** want claimed;
   - run preferences: targets per run, LinkedIn last, email drafts vs sending, government pack,
     weekly extras day, how they want to be notified.
   Work for any field and any career stage. Don't assume an office job, a portfolio, a degree or
   remote work, and pick boards for the candidate's own country and field from
   `references/source-catalog.md`.
4. Show the filled profile and get a clear "yes, that's right". These facts will be typed into
   forms in the candidate's name.
5. Save it somewhere every future run can read it:
   - a doc in the candidate's Claude Project (best for scheduled runs bound to that Project);
   - a private Google Doc (read with the Drive connector);
   - a local `profile.local.md` next to the skill (git-ignored), for Claude Code users, with
     `answer-bank.local.md` beside it.

Create the answer bank from `templates/answer-bank.md` in the same place, and copy in the answers
the candidate has already given.

Create the carry-over list and form drafts there too, from `templates/job-search-carry-over.md` and
`templates/job-application-drafts.md`. Use a `.local.md` ending if you keep them as local files.

Never put any of these filled-in files in a public repository. They contain contact details and pay.

## 2. Create or connect the tracker

1. If the candidate already has a sheet, read its header row and adopt its columns.
2. Otherwise create a Google Sheet with the header in `templates/tracker-header.csv`
   (Company, Role, Category, Status, Platform, Location, Applied on, Notes, Compensation,
   Deadline), freeze row 1, and record the spreadsheet ID, tab name and the tab's numeric sheetId
   (the `gid` in the URL) in the profile. The sheetId is needed for colour coding.

## 3. Check the tools

Find out what this session can use and write it into the profile's notes so later runs know:

| Capability | Used for | If missing |
|---|---|---|
| Google Sheets connector | tracker | local CSV, sent at the end |
| Gmail (or other mail) connector | reply check, job-alert emails, email drafts | skip those steps, say so |
| Browser (built-in pane or Chrome extension) | applying, reading portals | log openings as Not applied with links |
| Indeed connector | fast Indeed search | search Indeed in the browser |
| Subagents | parallel searching | search sequentially, rotate harder |
| Scheduled tasks | daily runs, deadline reminders | the candidate starts each run by hand |

Ask the candidate to sign in, in the browser the skill will use, to the portals they want applied
through (LinkedIn, Indeed, national boards). The skill never types passwords; it only uses
sessions that already exist.

## 4. Schedule the routine (optional)

If scheduled tasks are available and the candidate wants daily runs, create one with the prompt in
`templates/scheduled-task-prompt.md`, filled in. Pick a time when the candidate is usually away
from their desk but before they check their phone (an evening run means the summary is waiting in
the morning). Tell them which approval setting the task got; unattended runs that stop for
approvals don't get far.

## 5. Do a supervised first run

Run once with the candidate watching. Expect questions you couldn't anticipate (a screening
question about a tool, a language field). Save each answer to the answer bank
(`references/question-sheet.md`). It gets better every run; that is the point.
