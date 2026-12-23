# Changelog

All notable changes to this skill are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [1.3.0] - 2026-12-23

### Added
- Question sheet: every question from every waiting form in one message, grouped under each role,
  company and place, with saved answers, drafts to approve and questions that need an answer.
- Answer bank: replies are saved to the candidate's private bank before the forms are filled, so a
  question is never asked twice. (Announced in 1.1.0, but its files were not in that release.)
- Source packs for Latin America and Africa, a method for any other country, and boards for
  healthcare, teaching, finance, hospitality, science, trades and first jobs.
- Setup for people without a CV, a current job or a wish to work remotely.
- Human hand-off: leave the form open, one tab per waiting form, and say exactly what is needed.
- `tracker_dedupe.py` now says what to do with a match: skip, resume, retry or apply.

### Changed
- `workable_search.js` ships with a blank configuration and stops until it is filled from the
  profile. It used to default to one field and country and to drop junior and video editor jobs.
- Level checks follow the profile, so entry-level roles are kept for people who want them.
- README and HOW_TO_USE updated to match.
- Clear statuses: In progress when one human step would finish the form, Not applied otherwise.
- Drafted opinion answers are never submitted before the candidate approves them.
- Reply check and alert emails look back to the last run, so weekly routines miss nothing.

### Fixed
- `tracker_dedupe.py` treated different confidential employers, and different clients of one
  recruiter, as the same company. It also missed duplicates when titles were not in Latin letters.
- `workable_search.js` matched "India" inside "Indiana", matched company names as places, and ran
  longer than browser tools wait.

## [1.2.0] - 2026-12-23

- Published with a PDF only. The human hand-off rule planned for it ships in 1.3.0.

## [1.1.0] - 2026-12-22

- Added the CI workflow, issue templates and .gitignore. The answer memory announced in this release
  was missing from its files; it ships in 1.3.0.

## [1.0.0] - 2026-12-21

### Added
- `SKILL.md` workflow: profile load, reply check, job-alert emails, ordered source groups,
  verification, three-routes apply rule, append-only logging, deadlines, weekly extras, honest
  finish summary, run discipline and graceful degradation.
- Candidate profile template and a fictional example profile; all personal facts and
  preferences live in the profile, none in the skill.
- References: run checklist, source catalog (every-run groups, ~80-site master list with weekly
  rotation, regional packs for India, Gulf, UK, US, Canada, Europe, Asia-Pacific, niche boards),
  apply playbooks, reply check, tracker sheet, salary rules, government pack, finish summary,
  discovery and CV review, first-run setup.
- Scripts: `tracker_dedupe.py` (stats and duplicate check), `sheet_colours.py` (batchUpdate
  colour requests from an append result), `workable_search.js` (Workable board sweep).
- Scheduled-task prompt template, tracker header CSV.
- Tests, a pre-release validator, CI workflow and issue templates.
- HOW_TO_USE.txt: a plain-text guide for job seekers.
