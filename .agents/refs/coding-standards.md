# Coding standards

## Agent documents

Every skill file, agent file, `AGENTS.md`, and `CLAUDE.md` follows `skills/writing-for-agents/SKILL.md`, and the text a skill puts in front of a person follows `skills/technical-writing/SKILL.md`.

## Branches

Skill and agent prose names a branch by its role in the run: the **Base branch**, the current branch, or a recorded SHA such as `<start>`. A literal name like `master` assumes the user is on it, and a run started elsewhere then lands somewhere the user did not choose ([ADR-0055](../../docs/adr/0055-a-run-lands-on-the-branch-it-started-from.md)).

A command that builds on the Base branch after a test run or a dispatch names the SHA the run held when it last synced with that branch. Git reads a branch name when the command runs, and other sessions land in between. `cd5eeed` fixed `/implement`'s `commit-tree -p <base>`, which took a newer tip than the tree held and nearly undid another run's fix.

## Run scratch

A file only agents read during a run — a throwaway script, a screenshot, a transcript — is run scratch. The skill that writes it names where its run deletes it, and a halt keeps it for the resume. A file outlives the run only when a later session or skill reads it, and the prose names that reader. "So the user can look at it" names no reader: an earlier scratch folder was kept on that reason and piled up.

Run scratch lives inside the run's working tree, in a folder whose own `.gitignore` holds `*`. A host that isolates a session in its worktree refuses writes outside it, the git common directory included. `b6cdf22` moved the run's scratch folder in from `<git common dir>/proof/`, where Claude Code refused sub-agents' writes in five repos.

A draft an agent writes for a command to read, such as a `--body-file` text, goes in a folder made with `mktemp -d`. Prose that leaves the path to the agent gets `/tmp/<issue>-comment.md`, which two sessions on one Issue share: in mvdmio-suite #476 and #477 a failed command posted the other session's stale draft, and `173fa49` fixed `/triage`, `/pr`, and the GitHub Tracker template.

## Coined terms

Before a skill edit coins a term, grep `skills/` and `CONTEXT.md` for it. A skill may already use the words in another sense that never reached the glossary: "context folder" meant the folder holding a `CONTEXT.md` in a since-deleted `skills/implement/RUN-RECIPE.md` when a new path level nearly took the same name. A coined term gets its `CONTEXT.md` entry in the same commit.

## Copied implement passages

`/hillclimb` copies `/implement`'s worktree entry, run scratch, and landing passages. An edit to one of those greps `skills/hillclimb/SKILL.md` too and changes its copy in the same commit, whether or not a Hillclimb has hit the problem yet. `b6cdf22` and `2a305be` fixed the scratch folder and the `cd … &&` advice in the implement commands only, and the user filed #21 to bring `/hillclimb` along.

## Moved passages

An edit that moves, merges, or deletes a passage lists each duty the old passage carried — a `/maintenance-retro` call, a path level, a commit — and gives each one a home in the new text. `3e6a1f2` moved writing a map's Specs into a fresh session and left its Retrospective call behind. `f245997` deleted the CONTEXT-PATHS row for Decision tickets and lost their context subfolder. An ADR rewrite keeps every exception the old text stated: `ad43b88` cut ADR-0010 to "Snippets are banned" and lost the snippet that `## What to build` may hold.

## Loading other skills

A skill's step reaches a user-invoked skill (`disable-model-invocation: true` in its frontmatter) or a Library skill by path, as `skills/writing-for-agents/SKILL-MECHANICS.md` says ([ADR-0074](../../docs/adr/0074-skills-other-skills-follow-are-read-by-path.md)). A hand-off between two since-deleted skills, from `/diagnosing-bugs` to `/improve-codebase-architecture`, named the bare `/name` and never fired. A link to the Retrospective skill's file whose text was its bare slash command fared little better: on 2026-10-17, 22 of 24 `/triage` sessions loaded that command as a skill instead, were refused, and skipped the Retrospective. A step that ends where `/implement` or a typed session skill such as `/grill-with-docs` would start tells the user to run it: those stay one run the user starts ([ADR-0067](../../docs/adr/0067-implement-is-model-invoked-so-a-goal-can-start-it.md)).

## Hosts

Skill and agent prose names the agent to dispatch (`skills:explorer`, a sub-agent), never the host tool that dispatches it, such as Claude Code's Agent tool or a `subagent_type=` argument. The plugin also runs on Grok, where those names do not exist.

A command skill or agent prose hands an agent is **plain**: every argument spelled out, run from the working directory. A value such as a path from `git rev-parse` is resolved once and handed on as a literal path, never as a `$(…)` to paste into commands. Claude Code refuses other forms in a session it isolates in a worktree — a `cd` or `git -C` to another path, a shell variable, `$(…)`, a heredoc — and refused about 70 such commands across nine `/implement` runs before `2a305be`.

Prose that has an agent wait on work it started — a reviewer, a background build — names that work's own report or exit as what it waits on. Left to choose, an agent waits with a `sleep` or a watch that outlives the work and wakes it after it has reported: an implement sub-agent reported twice that way in mvdmio-suite #285, and `dc798c0` fixed it.

## Rules that two skills share

An edit that adds a rule about how one skill treats a finding, a decision, or a document greps `skills/`, `agents/`, and `docs/adr/` for the opposite rule and changes it in the same commit. `3cb0426` told `/code-review` to raise a Hard violation "whatever the Spec says" while `skills/implement/SKILL.md`, `agents/implementer.md`, and ADR-0026 told the Implementer to decline a finding the Spec contradicts. In mvdmio-suite #483 and #491 the Review raised the declined finding again, and one run stopped to ask a person (#42, #43).
