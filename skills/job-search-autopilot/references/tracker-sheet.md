# Tracker sheet

The tracker is the candidate's record of every opening the routine touched. It has to stay
trustworthy across hundreds of rows and many sessions, which is why it is append-only.

## Columns (default)

| Col | Header | What goes in it |
|---|---|---|
| A | Company | Employer name; for recruiters, `Recruiter (client: X)` or `Recruiter (client confidential)` |
| B | Role | `=HYPERLINK("<posting URL>","<role title>")`, using only a URL you actually opened; plain text if none |
| C | Category | Exactly one of the profile's categories (default: National, International, Government Job, Government Tender) |
| D | Status | Applied, In progress, Not applied, Declined |
| E | Platform | Where the application went or the posting was found: Indeed, LinkedIn, Naukri, Workable, company careers, email draft... |
| F | Location | City, country; or `Remote (worldwide)` / `Remote (EU)`; add `on-site` / `hybrid` |
| G | Applied on | Today, `YYYY-MM-DD` |
| H | Notes | Start with the industry (agency / brand / film / tech...), then the reason if not applied, routes tried, screener answers worth knowing, salary basis for foreign roles |
| I | Compensation | Exactly as shown on the posting, with currency and period (`15-18 LPA`, `AED 15,000 a month`, `USD 70-90k a year`); for government jobs the pay scale; for tenders the tender value; `Not listed` only if truly none |
| J | Deadline | Government items and anything with a hard closing date: `YYYY-MM-DD` or `Not stated` |

If the candidate's sheet has a different header, follow theirs and map these meanings onto it.
Check the header at the start of every run because people rearrange columns.

**Home market vs international.** Category `National` means the candidate's home country
(including remote roles limited to it). `International` covers roles abroad and remote roles open
across borders.

## Reading safely

The sheet gets large. Read the whole used range with the "save result to file" option, then
work from the file:

```bash
python3 -I scripts/tracker_dedupe.py stats --sheet <saved.json>
python3 -I scripts/tracker_dedupe.py check --sheet <saved.json> --company "Acme Studios" --role "Content Lead"
python3 -I scripts/tracker_dedupe.py check --sheet <saved.json> --candidates candidates.json
```

`check` matches company and role loosely: it ignores case, punctuation, legal suffixes like
"Pvt Ltd" and bracketed notes, and it flags the same company with a similar role (another grade
of the same job). Treat a "similar" hit as a duplicate unless the postings are clearly different
jobs. Each result also has an action, based on the status of the matching rows:

| Action | Meaning |
|---|---|
| skip | already applied to or declined |
| resume | In progress: read its Notes, then finish the missing step |
| retry | only Not applied rows: try again if what blocked it has changed |
| apply | nothing similar in the tracker |

## Writing safely

1. **Append only.** Use the append operation on the tab (range `'<Tab>'!A1`). Never update cells
   by row number. Rows move when people sort or insert.
2. **One row per opening**, in the column order above.
3. **Re-read the appended range** from the append result's `updatedRange`. Check that column B
   shows the role title (not a raw formula or plain text). If the formula didn't evaluate, write
   it again with the update-formulas operation on exactly that range.
4. **Record changes as new rows.** Applied later, declined, interview: append a new row that points
   to the original row number in Notes.

## Colours

Apply right after appending, only to the new rows, columns A–J. Never recolour existing rows.

| Rows | Background (RGB 0–1) |
|---|---|
| Government Job, Government Tender | yellow: red 1, green 0.95, blue 0.4 |
| International | green: red 0.72, green 0.88, blue 0.72 |
| National | no fill |
| Status Declined (any category) | red: red 0.96, green 0.60, blue 0.60 (overrides the category colour) |

`scripts/sheet_colours.py` turns the append result into the `batchUpdate` requests:

```bash
python3 -I scripts/sheet_colours.py --sheet-id 123456789 \
  --updated-range "'Applications'!A606:J610" \
  --categories International,National,International,Government Job,National
# or, for a block of declined rows:
python3 -I scripts/sheet_colours.py --sheet-id 123456789 --updated-range "'Applications'!A611:J612" --status Declined
```

It prints JSON you pass as the `requests` of the spreadsheet `batchUpdate`. It computes 0-based,
end-exclusive row indexes from the A1 range, which is where hand-computed requests usually go
wrong.

## If the sheet connector is unavailable

Write the rows to `tracker-<date>.csv` with the same columns, send it at the end, and say in the
summary that the rows still need to be pasted into the tracker.
