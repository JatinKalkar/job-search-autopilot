# Reply check and job-alert emails

Two inbox passes, both before any new searching: employer replies first (they are time-sensitive),
then job-alert emails (they are fresh leads).

Never reply to, forward, archive, label or unsubscribe from anything during these passes. The skill
reads mail; the candidate answers it.

## Part 1. Employer replies

### Search

Search back to the last run, and at least 3 days (a weekly routine needs `newer_than:8d`), leaving
out alert newsletters. Other mail services (Outlook and so on) work the same way with their own
search syntax, and employers may write in the candidate's language, so add those phrases too. A
Gmail example:

```
newer_than:3d (unfortunately OR "other candidates" OR "not selected" OR "not shortlisted"
OR "regret to inform" OR "will not be moving forward" OR "position has been filled"
OR "decided not to proceed" OR "application update" OR interview OR assessment
OR "next steps" OR shortlisted OR "your application")
-from:jobalert.indeed.com -subject:("job alert" OR "jobs for you") -category:promotions
```

Don't exclude LinkedIn wholesale: some employers' rejections arrive through LinkedIn's
notification address.

Also look at starred messages and anything from an ATS domain (greenhouse-mail.io,
candidates.workablemail.com, lever.co, ashbyhq.com, myworkday.com, smartrecruiters.com, zoho).
Search results are previews: open each thread in full before deciding what it says.

### Classify

| Kind | Signals | Action |
|---|---|---|
| Rejection | "moving forward with other candidates", "not selected", "regret", "position filled", "decided not to proceed" | Append a Declined row (red) |
| Positive | interview invite, call request, assessment, "next steps", request for portfolio or details | Append an In progress row; put it first in the summary with date, time and link |
| Acknowledgement | "thank you for applying", "we received your application" | If the latest row is In progress, the candidate finished it themselves: append an Applied row. Otherwise nothing to log |
| Unclear | anything else from an employer | Mention it in the summary; don't log |

### Match and log

1. Match to the tracker by company and role with `scripts/tracker_dedupe.py check`. ATS emails
   often name the role in the subject.
2. Skip rejections already logged as Declined for that company and role.
3. Append (never edit the original row):
   - same Company, Role, Category, Platform, Location, Compensation as the original;
   - Status: `Declined` (or `In progress` for positive replies);
   - Applied on: today;
   - Notes: `Declined by employer on <email date>: <one-line reason>; original row <n>`, or for
     positive replies `<what they asked for>, <date/time>, <link>; original row <n>`.
4. Colour Declined rows red (`scripts/sheet_colours.py --status Declined`).

If a reply matches nothing in the tracker, report it anyway; the candidate may have applied
outside the routine.

## Part 2. Job-alert and recommendation emails

### Search

Back to the last run, and at least 2 days, from the portals the candidate uses. A Gmail example:

```
newer_than:2d (from:indeed OR from:linkedin OR from:glassdoor OR from:naukri OR from:foundit
OR from:jooble OR from:wellfound OR from:himalayas OR from:workable OR from:bayt
OR from:gulftalent OR "job alert" OR "jobs for you" OR "recommended" OR "is hiring"
OR "new jobs")
```

Add the candidate's own portals. Leave out "your application was sent" confirmations; they
belong to the reply check.

### Extract

Alert emails are long. Save each thread to a file when the tool offers it and pull out the job
cards (company, title, location, pay, link) with a short script run with `python3 -I`. Then:

1. Dedupe against the tracker (`scripts/tracker_dedupe.py check --candidates file.json`).
2. Keep roles that fit (domain, level, pay floor, location rules).
3. Open each kept role's live page (email tracking links can be opened in the browser) and verify
   it is open and recent.
4. Apply under the normal playbooks; log with the right category and Platform set to the portal.

Skip wrong-level, out-of-domain, on-site-elsewhere, equity-only and expired roles, and count them for
the summary line: `Job-alert emails: <emails read>, <roles found>, <new vs already logged>,
<applied>, <skipped and why>`.
