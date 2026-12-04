# A Maintenance skill applies document and settings edits, and files what needs new code

A **Maintenance skill** runs without a Spec or a review, so it changes only what is cheap to check and cheap to undo. It applies edits to documents, such as Steering files, Coding standards, ADRs, and `CONTEXT.md`, and to the settings of tools the repo already runs. It files any change that needs new code, such as an analyzer rule, a test, a type, a helper script, or a new tool in CI, as an Issue in `needs-grilling`. That Issue then goes through grilling, a Spec, and `/implement` like any other code change. A rule whose check is filed keeps its prose until the check lands. The one exception: when the `/maintenance-prune-agent-docs` eval deletes the whole file that holds the prose, the Issue is still filed, and quotes it.

## Considered Options

- **Writing every check in the run.** Rejected: new code in a repo the skill does not know well would land without a Spec or a review, inside a commit made for document upkeep.
- **Filing new-code Issues in `needs-triage`.** Rejected: triage would only send a check that a Maintenance skill already justified on to grilling.
- **Filing every change, documents included.** Rejected: document upkeep is the whole job of `/maintenance-doctor`, and an Issue per edit would stop it from doing any.

## Consequences

- `/maintenance-retro` files its Structural fixes and new-code checks in `needs-grilling`.
- A prose rule can outlive the run that judged it enforceable, until its Issue lands.
