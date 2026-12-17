# A grilling session treats a fix its brief names as a proposal

When a `/grilling` session starts from a written brief, such as an Issue, and that brief names a fix, the session does not take the fix as settled. D1 states the brief's goal in one sentence that names no fix, and D2 states the fix as the brief's proposal. Before converging, the session sketches two or three ways to reach the goal from the facts and weighs them against the smallest version that still does the job. An alternative that a reasonable owner might pick becomes a Question with the proposal as one option. When the proposal plainly wins, one Declaration names the alternatives and why they lost. The session also names the belief the chosen plan rests on most, and checks it when a cheap check exists. An Issue is often written before anyone has read the code, so the fix it names is a guess made with fewer facts than the session will have.

A fix typed into the prompt is not a proposal in this sense. It is a choice the person is making right then, and grilling restates it as the scope, as before.

For a bug, the session also searches the Tracker and the git log for earlier fixes, as `/triage` does, and applies [Attack the premise](../../skills/to-spec/PRINCIPLES.md#attack-the-premise) when two or more of them failed.

[ADR-0065](0065-a-spec-takes-the-smallest-change-that-does-the-job.md) still counts a line an Issue states outright as a settled choice for `/to-spec`. After a grilling session, `/to-spec` builds from the confirmed Read-back, where the proposal has either been kept or been replaced by an answer the person gave.

## Considered Options

- **A five-step Premise check with three triggers, as #99 first proposed.** Rejected: its `/why` step repeats a rule grilling already has. Its printed list of facts and assumptions adds output to every session it runs in without changing what gets built. Its "large or hard to reverse" trigger would fire on most sessions.
- **Reporting every finding as a Declaration, and asking only when the goal itself changes.** Rejected: silence accepts a Declaration, so the session could replace the person's fix with another one in a line they skim past. Choosing between two fixes is a decision only the person can make.
- **Splitting goal and proposal without comparing alternatives.** Rejected: the proposal would stay the only option on the table, and the session would still converge on it.
- **Running the check on a fix typed into the prompt too.** Rejected: every direct request would gain a goal line and a comparison, for a choice the person made a moment ago.
