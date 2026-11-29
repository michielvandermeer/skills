# A Verification step becomes a test written before the change

When a Spec has Verification steps and the repo has tests that can drive the surface they use, an `/implement` run's first Implementation step turns each one into a test in the repo's own suite, before any change exists. A fresh Implementer that builds none of the change writes them, and each test of new behaviour must fail on its commit. The Verifier then runs them as part of the whole suite, reads each Verification step against its test, and carries out by hand only the ones no test can express. The tests land with the change and stay as regression tests.

The Verifier took 39% of `/implement`'s cost over 59 mvdmio-suite runs from 2026-11-26 to 2026-11-29, and $192 of its $465 went to turns that only issued a mechanical command. A Verification step took a median of 24 browser commands over 15 turns, and each turn re-read the Verifier's whole context. 94 of 110 Verifies passed, so most of that money checked a change that was already right. A test costs nothing to run again in the next Iteration, after a rebase, or in CI on the next change to the same page.

## Considered Options

- **A separate script driven through the Verify skill against the launched dev app.** Rejected: it needs a new runner step in `/implement`, and nothing runs the scripts between runs, so they break unnoticed when a page changes. A test in the suite is run by the whole-suite step that already exists, and by CI.
- **Tests written after the first Iteration's Implement, against the changed code.** Rejected: a test written from what the code does tends to pass on that code, so nothing shows it would fail on a broken change. Written first, a test of new behaviour must fail at the base, which is the cheapest check against a weak test.
- **The Planner writes the tests.** Rejected: the Planner slices and writes no code, and the tests would grow its job into building.
- **The main session runs the suite and dispatches the Verifier only on a red result.** Rejected: the Spec-against-diff reading would move to the Opus Reviewer, which costs more per turn, and the loop's shape would change. Without the driving, the Verifier's reading costs a handful of turns.
- **One test framework the skills name, such as Playwright.** Rejected: consuming repos build Android apps and REST APIs too. Each repo uses the kind of test it already has for a surface.

## Consequences

- An Implementer after the first Implementation step leaves its tests alone unless a Verify finding names one, and declines with a reason when it believes one is wrong. The Verifier judges that reason in the same Iteration.
- A repo with no tests for a surface gets today's behaviour for that surface's Verification steps. `/setup` adds no test framework.
- A test a later Implementer adds that repeats one of these is a surplus test under [ADR-0087](0087-a-review-flags-a-surplus-test-as-it-flags-a-missing-one.md).
- The change was kept only after full reruns of both Recorded runs showed every candidate run cheaper than every baseline run ([ADR-0086](0086-implement-cost-is-measured-by-replaying-a-recorded-run.md)).
