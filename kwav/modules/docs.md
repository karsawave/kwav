# Module: docs

Two modes: audit (`/kwav docs`) and generate (`/kwav docs generate`, alias `/kwav docs buat`).

## Audit mode

### Goal

Judge whether documentation is complete and matches the code.

### Tiers

- **Required:** 1, 2, 3.
- **If the feature exists:** 4 (API), 5 (database), 6 (deploy).
- **Later:** 7.

### Checklist

For each document, judge two things: present or not, and current or stale. Stale means concrete evidence: a command that does not exist, an env variable no longer used, a removed endpoint.

1. **README.** Project purpose, prerequisites, how to run.
2. **Local setup.** Steps can be followed from scratch.
3. **`.env.example`.** (Merge with `sdlc.md` item 2.)
4. **API docs.** OpenAPI/Swagger, Postman collection, or an endpoint list. Compare with the actual routes.
5. **Architecture diagram and ERD.**
6. **Deploy and rollback runbook.**
7. **Changelog.**

## Generate mode

### Rules

- Write to `docs/`. Never overwrite. If `docs/README.md` exists, write `docs/README.kwav-new.md`.
- Write only what really exists in the code. Anything that cannot be confirmed is marked `TODO: <what to fill in and why it could not be confirmed>`.
- Documents follow the report language (see SKILL.md "Language").
- The anti AI slop rules in SKILL.md apply in full.
- Run the `system` analysis first if it has not run in this session.

### Files generated

1. **`docs/README.md`.** Purpose (from code and any old README), prerequisites (from `composer.json`, `package.json`, Dockerfile), local setup, test commands.
2. **`docs/architecture.md`.** Component map and data flows from `system`, as a Mermaid `flowchart`.
3. **`docs/api.md`.** Endpoint list from route files: method, path, handler (`path:line`), middleware/auth. If OpenAPI exists, link it instead.
4. **`docs/erd.md`.** Mermaid `erDiagram` from migrations or schema. Relations only from written foreign keys or ORM relations.
5. **`docs/runbook.md`.** Deploy and rollback steps from existing scripts, CI, or Dockerfile. Steps not visible are marked `TODO:`.
6. **`docs/gushot.json`** (only if the project has a UI). A draft from the routes or pages found, following [../templates/gushot.json.example](../templates/gushot.json.example). Password is always `{{APP_PASSWORD}}`, username `{{APP_USER}}`. Pages behind login get `"login": true`.

When done, list the files written and the number of `TODO:` per file.

## See also

- Component map: `system.md`.
- `/kwav guide` uses `docs/gushot.json`.
