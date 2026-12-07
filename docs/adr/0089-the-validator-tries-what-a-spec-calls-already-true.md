# The Validator tries what a Spec calls already true

A Spec can reach `/implement` with a check or a figure that the default branch already contradicts, and the run finds that out after the building is paid for. So the **Validator** marks each setup condition and expected result in How to Verify It `(changes)` or `(already true)`, and tries everything the Spec says is already so on a clean copy of the default branch: each `(already true)` part, each Stop rule figure, and each claim about an outside service. It corrects a plain fact itself. Any other failure, and a fixed Stop rule limit the default branch already breaks, is a **failed check**. A failed check is put to a person, and `/to-spec` writes the Spec to its Issue only when a fresh Validator's report names none ([ADR-0052](0052-a-fresh-validator-checks-a-new-spec.md)).

## Considered Options

- **Leaving these parts to the Verifier.** Rejected: the Verifier runs after the build, when a check that was false from the start can only halt the run or send it back for a ruling.
- **Treating a failed check as an open question that leaves the write free.** Rejected: the run would start on something already known to be false.
- **Marking only whole Verification steps.** Rejected: a false expected result can sit inside a check about new behaviour, as "no sideways scrolling" did inside checks about a new layout in mvdmio-suite #1526 and #1527.
- **Running the parts in the current checkout.** Rejected: uncommitted edits, yours or another session's, could make a check pass.
- **Fetching the default branch first.** Rejected: `/implement` builds from the local branch.
- **Reading about an outside service in place of calling it.** Rejected: the claim about the service is the thing under test.
- **Paid calls to outside services.** Rejected while nobody has set a budget for them. A part that needs one is recorded as not run.

## Consequences

- Writing a Spec takes longer, mostly when the app has to be started.
- A check may start the app through the **Verify skill** and call outside services, through free calls and test modes only. It leaves changed the draft and, in a repo that did not ignore the run worktree folder, one line in the local ignore file.
- Further Notes records the date, the commit, and the result of each part tried. A part that cannot run is recorded with its reason, and the Spec is still written.
- The Verifier and `/implement` do not read the marks.
- A Spec is not tried again when the default branch moves after it is written.
