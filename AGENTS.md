# mvdmio Skills

This repo *is* the skills. Every change is prose in a `SKILL.md` or a supporting reference file. The host invokes the **installed plugin**, not this checkout.

## Shared rules

- Work on the repo's default branch unless a skill or the user names a branch. This overrides any default that creates branches.
- Preserve the worktree: parallel sessions share each checkout. Inspect existing changes before editing and leave them intact. When the index already holds another session's staged changes, commit with `git commit -- <your paths>`; for a file another session also edited, stage only your hunks (`git apply --cached` of your filtered diff) and run plain `git commit`.
- Search early. Quote exact errors.
- Ask when blocked, or when the design has more than one reasonable path.
- Telegraph style in replies and agent docs: drop filler and grammar.
- The main session orchestrates. Delegate work that runs in parallel, needs a reader who has not seen the work, or reads more than the main session needs again, at a model and effort that fit the task. When you know which file or command holds the answer, look it up yourself.
- [judgement] Prefer small diffs over broad refactors. Keep files under ~500 lines; tests may exceed it. Add an abstraction only once a second use exists. Ship no backward-compat shim unless real consumers or persisted data need one.

## Changing this repo

A change here goes grill, Spec, `/implement`, as in any consuming repo. A confirmed `/grill-with-docs` Read-back that names a change commits and pushes its glossary, ADR, and Vision edits to `master`, `/to-spec` writes the Spec labelled `ready-for-agent`, and `/implement` builds it in its own branch and worktree and lands it on `master`. A Read-back that names no change writes no Spec, and keeps glossary entries and Vision lines already written.

**Changelog**: when a user of the skills could notice the change, the session driving `/implement` writes its entry once, after Review and before landing, from the Spec, the Implementation step Outcomes, and the run's diff. Implementers leave `CHANGELOG.md` alone. Under `# Changelog`, newest first: a `## yyyy-mm-dd: <title>` heading of at most six words, then one paragraph of at most three sentences a user of the skills reads once — what changed for them, and what went wrong before. A change only an agent or a maintainer of this repo notices, such as a `/maintenance-retro` edit, gets none.

Once the run has landed and pushed `master`, point the installed plugin at it: `claude plugin marketplace update mvdmio`, then `claude plugin update skills@mvdmio` (on Grok, `grok plugin update`). Both hosts install from origin, so an unpushed commit never reaches them.

## Editing agent documents

Match `skills/writing-for-agents/SKILL.md` on every skill file, `AGENTS.md`, or `CLAUDE.md` you edit. Outside an `/implement` run, before the commit, run `/writing-for-agents` on them as a review pass over the diff and fix what it finds. Inside one, the Reviewer judges by it through `.agents/refs/coding-standards.md`.

Human-facing skill output runs at `skills/technical-writing/SKILL.md` — see [ADR-0009](docs/adr/0009-skill-output-follows-technical-writing.md).

`CONTEXT.md` is the glossary for how the skills talk about the documents they read and write, and about each other. Use its terms exactly; add to it when a change coins one. Rules belong in an ADR.
