# Module: sdlc

## Goal

Development and release process: setup, branching, CI/CD, versioning, migrations in the pipeline, rollback.

## Tiers

- **Required:** 1, 2, 3, 9.
- **If the feature exists (CI/CD or automated deploy):** 4, 5, 7, 8.
- **Later:** 6, 10.

## Checklist

1. **README and local setup.** The README covers prerequisites, install, run, and test. Walk through the steps mentally and note missing ones.
2. **Complete `.env.example` with no secret values.** Every variable the code reads (`env(`, `getenv(`, `process.env.`, `ConfigService.get(`) is in `.env.example`. Values are placeholders.
3. **Branching strategy.** Main branch protected (not visible from the repo, ask), PR or review flow visible in history (`git log --merges`).
4. **CI runs tests before deploy.** The deploy step depends on the test step.
5. **CI secrets in a credential store.** No literal tokens, passwords, or keys in `Jenkinsfile`, `.github/workflows/*.yml`, `.gitlab-ci.yml`. Use `secrets.X`, credentials binding, protected variables.
6. **Versioning and changelog.** Release tags, `CHANGELOG.md`, version in `package.json`/`composer.json`/`pubspec.yaml`.
7. **Migrations in the pipeline**, with a backup before production migrations.
8. **Rollback plan.** A way back to the previous version (old image tag, release folder, migration `down`). None at all = 🟡.
9. **Lock file committed.** (Merge with `security.md` item 41.)
10. **Staging** or preview environment before production.

## See also

- Tests in CI: `test.md`.
- Safe migrations: `db.md`.
- Runbook docs: `docs.md`.
