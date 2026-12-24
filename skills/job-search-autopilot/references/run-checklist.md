# Run checklist

Use this as the template for the run's task list (one task per line marked **[task]**) and as the
checklist you tick before writing the summary. Lines in angle brackets come from the candidate
profile. Drop the lines for packs the profile turns off; everything else is every run.

A source counts as **checked** when it was actually opened or searched in this run, even if it had
nothing new ("no domain roles" and "0 new, 6 already in tracker" are both checked). It counts as
**not reached** only with a reason: blocked (login wall, paywall, bot check, site down, empty render)
or carried over to the next run.

## A. Start

- [ ] Profile loaded and read in full; note anything new since last run (change log)
- [ ] Answer bank loaded; questions still waiting noted
- [ ] Carry-over list loaded; one task per entry, ahead of section B
- [ ] Tracker read, saved to a file, header checked, dedupe index built
      (`scripts/tracker_dedupe.py stats`)
- [ ] Today's rotation slice of the master site list noted (`references/source-catalog.md`)
- [ ] Task list created from section B

## B. Source groups (one task each)

- [ ] **[task] Reply check**: inbox, back to the last run (at least 3 days); declines logged red, positive replies logged
      In progress and flagged for the top of the summary
- [ ] **[task] Carry-over**: unfinished sources searched one by one; waiting forms reopened and refilled
- [ ] **[task] Job-alert and recommendation emails**: back to the last run (at least 2 days); every fitting role verified
- [ ] **[task] Home-market boards**: <boards from profile / catalog>, every target title +
      alternative titles, for <preferred cities> and remote-in-country
- [ ] **[task] Target-region boards**: <regions in order>, each target title
- [ ] **[task] Remote-worldwide stream**: fully remote roles open to <home country>; skip
      country-restricted, time-zone-locked and authorisation-locked postings
- [ ] **[task] ATS feeds**: Workable (`scripts/workable_search.js`), Greenhouse, Lever, Ashby search
      queries
- [ ] **[task] Google Jobs and aggregators**: at least 6 title queries in <city> + 3 remote
- [ ] **[task] Master site list**: today's slice (or every site, if the profile says so)
- [ ] **[task] Company and agency career pages**: at least 10 from <rotation list>, rotating
- [ ] **[task] Government jobs** (pack): every listed portal, all listing pages
- [ ] **[task] Government tenders** (pack): every listed portal; stale-cache check
- [ ] **[task] LinkedIn** (last, if the profile says so): listings, Easy Apply, hiring posts
- [ ] **[task] Weekly extras** (on <day>): hidden roles, 20 openings, skills, CV review doc

## C. For every opening found

- [ ] Opened the live posting; it is open and recent (≤ ~3 weeks)
- [ ] In domain, at level, pay not below floor (pay written exactly as shown)
- [ ] Location / remote terms / authorisation workable for the candidate
- [ ] Not already in the tracker (company + role, including other grades)
- [ ] Every form question collected; open ones on the question sheet under that role
- [ ] Applied via route 1 → route 2 → route 3 before any Not applied
- [ ] Success confirmed from the platform's own evidence
- [ ] Row appended; Role cell is a working hyperlink; Notes start with the industry and, if not
      applied, exactly why

## D. Before finishing

- [ ] Appended range re-read and correct (no raw formulas, no shifted columns)
- [ ] New rows coloured (international green, government yellow, declined red)
- [ ] Deadline reminders created for dated items (pack), no duplicates
- [ ] Every task in B is checked, blocked (with the reason) or carried over; none marked complete
      without being searched
- [ ] Carry-over list and form drafts updated; finished entries removed
- [ ] Open tabs listed and confirmed: one per unfinished form, each with its next step
- [ ] Targets: international <x>/<target>, home market <y>/<target>; if short, say why
- [ ] Summary sent using `references/finish-summary.md`, replies first, coverage checklist included
- [ ] Anything the candidate must do themselves listed with links (logins, CAPTCHAs, uploads,
      unanswered screening questions)
- [ ] Question sheet sent in one message, grouped by role, company and place
- [ ] New answers saved to the answer bank; new preferences to the profile's change log

## E. Red flags that mean "go back"

- The run took a few minutes.
- Applied count is 0 but candidates were found (did you try three routes each?).
- A source group has no line in the summary.
- A Not applied row has no reason.
- A task is marked complete but its source was never searched.
- Any answer typed into a form that you can't point to in the profile, answer bank or CV.
