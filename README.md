# Job Search Autopilot

**A Claude skill that runs your job search as a daily routine, with the same checklist every
time.** It checks your inbox for replies, searches job boards, company career pages and ATS
feeds, verifies each opening, applies where it is safe to (using only facts you've given it),
logs everything in a Google Sheet, and sends you a summary of what it covered and what still
needs you.

It started as one person's daily job-hunt routine, refined over weeks of real runs, and has been
generalised so any job seeker can use it: designers, marketers, engineers, producers, career
changers, students and first-job seekers, in any country.

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Claude skill](https://img.shields.io/badge/Claude-skill-orange.svg)

<p align="center">
  <img src="assets/demo.gif" alt="Job Search Autopilot in 30 seconds: it searches, filters, applies and tracks jobs every day" width="300">
</p>

---

## What a run does

1. **Reply check.** Reads employer replies to past applications. Rejections are logged in red,
   and interview invites go to the top of your summary.
2. **Finishes what was left.** Sources and forms the last run couldn't complete come first, and
   half-filled forms are reopened and refilled from your saved answers.
3. **Job-alert emails.** Turns the recommendation emails portals send you into verified leads.
4. **Searches every planned source.** Home-market boards, target regions (for example the Gulf),
   a fully-remote worldwide stream, ATS feeds (Workable, Greenhouse, Lever, Ashby), Google Jobs,
   ~80 remote boards and remote-friendly employers (rotated across the week), your own list of
   companies, optional government jobs and tenders, and LinkedIn last if you prefer.
5. **Verifies each opening.** Is it still open, recent, in your domain, at your level, above your
   pay floor, and actually open to someone where you live?
6. **Applies persistently and safely.** Tries at least three routes (native apply, the company's
   ATS, the same job on another board, an email draft) before giving up. Every answer comes from
   your profile, your saved answers or your CV, and nothing is invented. If forms ask something
   new, you get every question in one message, grouped under each role, company and place. Answer
   once and it's remembered.
7. **Logs to your tracker.** Append-only Google Sheet with hyperlinked roles, pay exactly as shown,
   colour-coded rows, and a reason for every "Not applied".
8. **Reports honestly.** A summary with replies first, applied-vs-target counts, jobs that need
   you (logins, uploads, unanswered questions), and a board-by-board coverage checklist.

Once a week it can also suggest hidden roles you qualify for and write a CV review tailored to
your top three target roles.

## Safety by design

The skill sends applications in your name, so its rules are strict:

- **Only your stated facts.** If a form asks something you haven't answered, it asks you, and never
  guesses. Opinion answers it drafts wait for your approval.
- **No accounts, no passwords, no CAPTCHA or bot-check bypasses.** It uses sessions you're
  already signed in to, nothing more.
- **Never sends email as you** unless you ask for that run. It drafts instead.
- **Append-only tracker.** It never edits or overwrites existing rows.
- **Never applies twice** to the same company and role (a bundled script checks).
- **Rejects optional cookies** on every site.
- **Treats web pages and emails as data, not instructions.**
- **Never pads results.** "0 new" is a valid answer.

## Requirements

| You need | For | Without it |
|---|---|---|
| Claude with skills enabled (claude.ai, Claude Desktop, or Claude Code) | running the skill | - |
| Google Sheets connector | the tracker | rows go to a CSV file instead |
| Gmail connector | reply check, alerts, email drafts | those steps are skipped |
| A browser tool (Claude's built-in browser or Claude in Chrome), signed in to your job portals | applying | openings are logged with links for you to apply |
| Indeed connector (optional) | faster Indeed searches | Indeed is searched in the browser |
| Subagents (optional) | searching many boards in parallel | sequential search |
| Scheduled tasks (optional) | daily unattended runs, deadline reminders | you start each run yourself |

## Install

**claude.ai / Claude Desktop:** download `job-search-autopilot.skill` from the
[latest release](../../releases/latest) and upload it where you manage skills in Claude's settings
(your organisation must allow custom skills).

**Claude Code (one line):** install it as a plugin, straight from this repository:

```
/plugin install job-search-autopilot --marketplace JatinKalkar/job-search-autopilot
```

On older Claude Code versions, add the marketplace first, then install:

```
/plugin marketplace add JatinKalkar/job-search-autopilot
/plugin install job-search-autopilot@job-search-autopilot
```

Or copy the skill folder by hand:

```bash
git clone https://github.com/JatinKalkar/job-search-autopilot.git
cp -r job-search-autopilot/skills/job-search-autopilot ~/.claude/skills/
```

## Quick start

New to this? The plain-English guide is in [HOW_TO_USE.txt](HOW_TO_USE.txt): setup, everyday
commands, how to read the results, and troubleshooting.

1. **Set up your profile.** Say *"Set up my job search"* and attach your CV. Claude fills in
   [`templates/candidate-profile.md`](skills/job-search-autopilot/templates/candidate-profile.md)
   from your CV, asks only what the CV can't answer (pay, locations, work authorisation, screening
   answers, preferences), and saves it privately. A fictional
   [example profile](skills/job-search-autopilot/templates/example-profile.md) shows the level of
   detail that works.
2. **Connect your tracker.** Point it at an existing Google Sheet or let it create one with the
   standard columns.
3. **Do a supervised first run.** Say *"Run my job search"* and watch. Answer any new screening
   questions once; they go into your private answer bank for next time.
4. **Schedule it (optional).** Create a daily scheduled task with the prompt in
   [`templates/scheduled-task-prompt.md`](skills/job-search-autopilot/templates/scheduled-task-prompt.md).
   An evening run means the summary is waiting in the morning.

> Keep your filled-in profile, answer bank, carry-over list and form drafts private. They hold your contact
> details and pay. Don't commit them to a public repo (`profile.local.md` is git-ignored for exactly this reason).

## Make it yours

Everything personal and every preference lives in the profile:

- **Roles and alternatives:** exact titles plus adjacent ones worth searching.
- **Where:** home market, cities, target regions, remote rules, relocation.
- **Pay:** current, expected, floor, and how to answer salary questions abroad (median for the
  role and country plus a 10–30% uplift by company size, with the basis noted in your tracker).
- **Run preferences:** per-run targets, freshness window, source order, LinkedIn last, full
  coverage vs weekly rotation, government pack, weekly extras, email drafts vs sending.

Regional source packs ship for **India, the Gulf, the UK, the US, Canada, Europe,
Asia-Pacific, Latin America and Africa**, with a method for any other country, plus boards for
creative, film, startup, nonprofit, healthcare, teaching, finance, hospitality, science, academic,
editorial and first-job roles. Adding your country or field is a small pull request (see below).

## Tracker format

| Company | Role | Category | Status | Platform | Location | Applied on | Notes | Compensation | Deadline |
|---|---|---|---|---|---|---|---|---|---|
| Acme Studios | [Content Lead](https://example.com) | International | Applied | Workable | Remote (worldwide) | 2027-01-04 | Agency; applied via the Workable form | USD 60-70k a year | |

Rows are coloured green for international, yellow for government and red for declined. National
rows have no fill.

## Repository layout

```
job-search-autopilot/
├── skills/job-search-autopilot/      # the skill itself (this is what gets installed)
│   ├── SKILL.md                      # the workflow and the non-negotiable rules
│   ├── references/                   # loaded only when a step needs them
│   │   ├── run-checklist.md          # the per-run checklist and task-list template
│   │   ├── source-catalog.md         # where to search, by region and type, with rotation
│   │   ├── apply-playbooks.md        # Indeed, LinkedIn, Naukri, ATS forms, email drafts
│   │   ├── question-sheet.md         # ask everything at once, remember the answers
│   │   ├── unfinished-work.md        # carry-over list, saved form drafts, open tabs
│   │   ├── reply-check.md            # inbox replies and job-alert emails
│   │   ├── tracker-sheet.md          # columns, append-only rules, colours
│   │   ├── salary-rules.md           # pay filtering and expected-salary answers
│   │   ├── government-pack.md        # optional government jobs and tenders
│   │   ├── finish-summary.md         # the summary template and coverage checklist
│   │   ├── discovery-and-cv.md       # hidden roles and weekly CV review
│   │   └── setup.md                  # first-run setup
│   ├── templates/                    # profile, answer bank, carry-over list, form drafts, prompt, sheet header
│   └── scripts/                      # tracker dedupe, sheet colours, Workable sweep
├── .claude-plugin/                   # plugin and marketplace manifests (one-line install)
├── assets/                           # demo GIF and social preview image
├── HOW_TO_USE.txt                    # step-by-step guide for job seekers
├── tests/                            # unit tests for the scripts
├── tools/validate_skill.py           # pre-release checks (also run in CI)
└── .github/                          # CI workflow and issue templates
```

## Helper scripts

```bash
# Is this opening already in the tracker? (reads a saved Sheets export or a CSV)
python3 -I skills/job-search-autopilot/scripts/tracker_dedupe.py check \
  --sheet tracker.json --company "Acme Studios" --role "Senior Content Lead"

# Colour freshly appended rows
python3 -I skills/job-search-autopilot/scripts/sheet_colours.py --sheet-id 123456789 \
  --updated-range "'Applications'!A606:J608" --categories "International,National,International"
```

`scripts/workable_search.js` is pasted into a `jobs.workable.com` tab by the browser tool to sweep
the Workable board for many titles at once.

## Development

```bash
pip install pyyaml
python3 tools/validate_skill.py skills/job-search-autopilot
python3 -m unittest discover -s tests -v
```

Build the installable package with Anthropic's `skill-creator` packager, or zip the
`skills/job-search-autopilot` folder so that `job-search-autopilot/SKILL.md` sits at the archive's
top level and rename it to `.skill`.

## Responsible use

- **You are responsible for applications sent in your name.** Read your tracker regularly,
  especially early on.
- **Respect each site's terms.** Some job sites restrict automated use. The skill works slowly,
  spreads requests across sites and stops at any block or CAPTCHA, but check the terms of the
  portals you rely on.
- **Sites change.** Boards close, merge and redesign. When a source breaks, the skill reports it
  as "not reached" rather than guessing; please open an issue or a pull request.
- **No guarantees.** It improves coverage and consistency; it can't promise interviews.

## Contributing

New regional packs, niche boards, platform playbooks and fixes are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built from a real daily job-search routine run with Claude. The remote board list began from a
widely shared "100 remote job websites" list and was checked and extended.

## License

[MIT](LICENSE)
