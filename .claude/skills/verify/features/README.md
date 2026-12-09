# Skills verification map

The maintained source for verifying what a user of this plugin sees. Read this index, then the feature file for the skill under test, and drive it with `verify.py` as [../SKILL.md](../SKILL.md) describes.

## Baseline preconditions

- `python .claude/skills/verify/verify.py doctor` reports `doctor: ok`.
- Each journey runs in a run from `verify.py new`: a scratch repo with one commit and no remote, and its own session.
- A Tracker-reading skill needs [setup](setup.md)'s local journey first.

## Driving conventions

- One user message per `verify.py turn`. Send the slash command or plain request a user types, then answer each question in its own turn.
- Answer as the user would: only what was asked, in the form asked.
- Prepare repo state, such as a file to review or an Issue to implement, by writing and committing it in the scratch repo before the first turn. State the skill should produce is left to the skill.

## Proof and skip reporting

- Every proof names the run folder, the plugin commit from `meta.json`, and whether the tree was dirty.
- Prove an end state by reading the scratch repo or the transcript, not the final message.
- Report a journey that could not reach its end state with the turn that stopped and the precondition that was missing. Never shorten the journey to make it pass.
- A journey not driven stays unverified, even when a neighbouring one passed.

## Feature entry contract

Each feature file has an H1, one paragraph on the user-visible behaviour, and four H2s in order: `Sub-features`, `How to get to it (user POV)`, `Driving it with verify.py` (starting with `Preconditions:`), and `Gotchas`.

## Features

- [Setup](setup.md) — writes and commits the Tracker ref. Driven end to end on 2026-10-15.
- [Code review](code-review.md) — two reviewers, Standards and Spec, nothing written.
- [Grill with docs](grill-with-docs.md) — rounds, glossary and ADRs, a Spec on a confirmed read-back.
- [Hunt application improvements](hunt-application-improvements.md) — Hunters through the app the Verify skill starts, a ranked seed, then triage. Driven on 2026-11-21.
- [Implement](implement.md) — the implement loop in a worktree, landed on the starting branch as one commit.
- [Maintenance prune agent docs](maintenance-prune-agent-docs.md) — sorts a repo's agent-facing text, runs a blinded eval behind a plan, and deletes the text that lost, in one commit. The stop below three sessions, the run that asks for tasks, the full run, and the Usage guard were driven on 2026-12-04.
- [Model invocation](model-invocation.md) — whether a description fires on a plain request.
- [Retro](retro.md) — reads a Window of sessions, applies High-priority edits in one commit, and files a Structural fix as an Issue. The stop below three sessions was driven on 2026-11-04. Acting on a Lesson was last driven on 2026-10-19, before the Window.

- [Writing for agents](writing-for-agents.md) — reviews a file against the standard and names each break; the answer differs between runs, so run it twice.

Not yet mapped: the other 19 skills.
