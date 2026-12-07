# Module: test

## Goal

Judge whether tests actually protect the important flows.

## Prohibition

Never suggest deleting or skipping a failing test. A failing test is a signal. Suggest finding the cause in the code or fixing the test's assumption.

## Tiers

- **Required:** 1, 2, 3.
- **If the feature exists:** 4 to 8 (when tests exist).
- **Later:** 9, 10.

## Checklist

1. **Any tests at all.** Look for `tests/`, `test/`, `*_test.*`, `*.spec.ts`, `*.test.ts`, `phpunit.xml`, `jest.config`, `vitest.config`. No tests in a project with money or personal-data logic = 🟠.
2. **Critical flows covered.** Compare with the flows from `system` (login, transactions, authorization). Name flows with no tests.
3. **Tests run in CI.** Look for `.github/workflows`, `.gitlab-ci.yml`, `Jenkinsfile`, `bitbucket-pipelines.yml` with a test step.
4. **Edge cases.** Negative input, maximum bounds, empty strings, unauthorized access, another user (IDOR), failing dependencies (API timeout, DB error).
5. **Over-mocking.** Tests that mock the unit under test, or every dependency until the test checks nothing.
6. **Skipped or deleted tests.** `markTestSkipped`, `->skip()`, `it.skip`, `xit`, `@Disabled`, `skip: true`. Also check `git log --diff-filter=D -- tests/` for deleted tests.
7. **Always-passing tests.** No assertions, `assertTrue(true)`, `expect(x).toBeDefined()` as the only check, try/catch that swallows assertion failures.
8. **Order- or time-dependent tests.** Shared global state, `sleep`, today's date with no fake clock.
9. **Integration tests** for queries and endpoints, not only unit tests.
10. **Coverage** is reported. Do not make the coverage number the main target.

## See also

- Access tests as another user and logged out: `security.md` item 51.
- Tests in the pipeline: `sdlc.md`.
