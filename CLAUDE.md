# CLAUDE.md

@AGENTS.md

## Releases

Only when asked. A release:

1. Bump the version in `skills/kwav/SKILL.md` (frontmatter, intro line, help block), `skills/kwav/templates/report.md`, `.claude-plugin/plugin.json`, and the version placeholder in `.github/ISSUE_TEMPLATE/false-finding.yml`.
2. Rename `## Unreleased` in `CHANGELOG.md` to `## kwav (Karsa Wave Audit) X.Y.Z · YYYY-MM-DD`.
3. Commit `Release X.Y.Z` on `development` and bring it to `main` as described in "Branches" in `AGENTS.md`. Then tag `vX.Y.Z` on `main` and push the tag. The `release` workflow runs `check` again, checks the versions, builds `kwav.skill`, and publishes the release with that CHANGELOG section as notes.
