# A fresh Validator checks a new Spec

`/to-spec` drafts a Spec in a temporary file, or in the Issue's own file on the local Tracker, and checks it against the repo before it writes the Spec to its Issue. The Driving session dispatches a **Validator** (`skills:validator`) with the draft's path and waits. The Validator runs `/validate-spec` on that path, corrects facts in the file, tries what the Spec calls already true ([ADR-0089](0089-the-validator-tries-what-a-spec-calls-already-true.md)), and returns the report. The Driving session shows the report. While a report names a failed check, it asks the person about each one, rewrites the draft, and dispatches a fresh Validator. Once a report names none, it writes the corrected draft to the Issue in one update, and then takes its commit step.

The Validator has not watched the Spec get written, so it reads the file. The repo walk stays in the Validator. The Driving session keeps the report.

## Considered Options

Keeping the check in the Driving session was rejected. That session watched the Spec get written, and it would also walk the repo.

Handing the Validator the conversation was rejected. The check would share the assumptions of the session that wrote the Spec.

On a Tracker outside the repo, writing the Spec to its Issue before the check, so the Validator corrects it there, was rejected. People watching the Issue would be notified of an unchecked Spec and again of each correction. A draft file keeps it to one update.

Asking the user to start a second session was rejected. The skills that call `/to-spec` wait for it to finish, and the write and the commit come after the check.

Holding the write and the commit for every open question was rejected. One flagged decision would stop every skill that writes a Spec. The report is shown, and open questions leave the write and the commit free to run. A failed check holds both ([ADR-0089](0089-the-validator-tries-what-a-spec-calls-already-true.md)).

Running the check in the Driving session after a Validator failure was rejected. The work would return to the session this split is for. A check that does not finish stops the run before the write. Corrections already in the draft stay.

Skipping the Validator on some Specs, or trying runs without it, was rejected (#94). Of 735 Validator reports from 2026-11-07 to 2026-12-09, 91% listed at least one correction to the draft, and 8 of the 150 since 2026-12-03 held a failed check. A correction does not prove the Spec would have been built wrong, so 91% is an upper bound. The counts are not split by Spec size, so no figure supports a skip on small Specs.

An unnamed sub-agent at the session's own effort was rejected. This check is a Spec-bound dispatch. Those agents are named and pinned in their agent files.

## Consequences

- `/to-spec` dispatches one Validator per Spec, and a fresh one after each rewrite that answers a failed check, and waits for each. Skills that call `/to-spec` stay as they are.
- Open questions leave the write and the commit free to run. A failed check holds them. The Issue's status becomes `ready-for-agent` or `ready-for-human` in the same update that writes the Spec. On the local Tracker, drafting leaves the status alone.
- A Validator that fails, returns no report, or stops short of a finished checklist, a repeated one included, ends the session before the write. The draft stays as the Validator left it, the write to the Issue does not run, and the glossary and ADR edits stay uncommitted. A later Spec, the caller's commit, and a Retrospective stay unstarted. On a map, a Spec already written to its Issue stays there, and its files stay uncommitted too, because the map's one commit has not run.
- The Validator is pinned to Sonnet at `effort: medium` ([ADR-0049](0049-agents-are-pinned-in-their-agent-files.md)). A host without `skills:validator` dispatches `general-purpose` with the same prompt. That dispatch has no pin.
