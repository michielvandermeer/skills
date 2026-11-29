# A Review flags a surplus test as it flags a missing one

The design principles a **Review** applies hold a principle for the surplus test, "One test per behaviour", beside the ones for the missing test. A test that fails on the same bug as another test, a case written as its own test where a Theory row or a catalog test would hold it, and a test of code with no branch are findings. "Test the failure cases" now asks for each error branch and edge once, at one seam, in place of one test per branch and per edge. A **Spec**'s Testing Decisions name the tests to add, one per behaviour no existing test fails on, and give a rule that reaches several apps or surfaces one test over that family.

In mvdmio-suite the count of test methods grew from 2,100 to 25,500 in six months, with tests at twice the production code in lines. An audit of 2,200 sampled tests ruled about 30% of them repeats: one rule proven through page, API, and Assistant tool, a family contract copied per member, and Theory rows past the branches of the code. Every gate in the pipeline could ask for a test and none could ask for fewer, so the only tests ever removed went in sweeps that followed a new lint rule. One in five code commits there touched tests alone.

## Considered Options

- **Leave the count to each repo's standards.** Rejected: mvdmio-suite already held "No duplicate tests" and "No test for code without a branch", and neither bound, because the Reviewer's principles named only the missing test.
- **A fixed cap of tests per Implementation step.** Rejected: the right count follows the branches a change adds, which a repo measures better in its own pre-review check.
- **Drop "Test the failure cases".** Rejected: an agent still writes the happy path first and stops there.

## Consequences

- A surplus-test finding is a **Judgement call** unless the repo's **Coding standards** state the rule, as mvdmio-suite's testing conventions do. There it is a **Hard violation** ([ADR-0079](0079-a-coding-standards-rule-is-hard-unless-marked-judgement.md)).
- A repo with a test budget in its pre-review check gives the Reviewer a number to cite.
