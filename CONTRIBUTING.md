# Contributing

Thanks for helping more job seekers. Contributions that help most:

- **Regional packs:** the boards that matter in your country, with URL patterns and quirks
  (`references/source-catalog.md`, section 4).
- **Niche boards** for a field (section 5).
- **Platform playbooks:** a reliable way through an application flow
  (`references/apply-playbooks.md`).
- **Dead or moved sites:** remove or update them; mention when you checked.
- **Script fixes** with a test in `tests/`.

## Ground rules

1. **No personal data.** Don't commit a real profile, CV, tracker export, email or phone number.
   Use `example.com` and invented names in examples. The validator rejects obvious slips.
2. **Keep the safety rules intact.** Changes that would have the skill invent answers, create
   accounts, type passwords, bypass CAPTCHAs or bot checks, send email without being asked,
   or edit existing tracker rows won't be merged.
3. **Explain the why.** The skill works best when instructions say why a step matters, not just
   "ALWAYS do X". Write for a capable reader.
4. **Keep `SKILL.md` lean** (under 500 lines). Detail goes in `references/`, loaded only when
   needed.
5. **Name sites you have checked.** Add a site only if you've opened it recently and it lists
   jobs publicly.

## Before opening a pull request

```bash
pip install pyyaml
python3 tools/validate_skill.py skills/job-search-autopilot
python3 -m unittest discover -s tests -v
```

Add a line to `CHANGELOG.md` under an "Unreleased" heading.

## Releasing (maintainers)

1. Bump `metadata.version` in `SKILL.md` and move the changelog entries under the new version.
2. Build `job-search-autopilot.skill` (a zip with `job-search-autopilot/SKILL.md` at its top level).
3. Tag `vX.Y.Z` and attach the `.skill` file to the GitHub release.
