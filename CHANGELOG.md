# Changelog

All notable changes to this skill are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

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
