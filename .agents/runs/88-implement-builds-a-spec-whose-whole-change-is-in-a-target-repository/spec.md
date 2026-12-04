# /implement builds a Spec whose whole change is in a Target repository

## Problem Statement

You file an Issue in one repository's Tracker, but the whole change belongs in another repository on your machine. For example, an Issue in `mvdmio-suite` asks for a change to the `skills` plugin. `/implement` has no path for this case. It works in the repository it started in, finds nothing to commit there when it lands, and treats git's refusal as a failure. After three tries it halts, though the work itself is finished.

The only way through today is to step outside the skill. Five runs between 2026-11-07 and 2026-12-04 did that. Each ran the whole loop in the other repository by hand, pushed it without asking, and closed the Issue with a cross-repository closing reference. Nothing in the skill says this is allowed, which repository's rules apply, or whether the push may happen.

## Solution

A Spec can name a **Target repository**: the one repository that holds its whole change, when that is not the repository whose Tracker holds the Issue. The Spec names it on a `Repository:` line, as a path relative to the root of the Issue's own repository, for example `Repository: ../skills`. `/to-spec` writes that line when the settled design puts the whole change in one other repository.

You start `/implement` from the Issue's own repository, as today. When the Spec has a `Repository:` line, the run claims the Issue there, then does all of its work in the Target repository, as if you had started it there:

- Its base branch is the branch the Target repository's checkout is on when the run starts, read again on a resume.
- Its worktree, run folder, Review, and Verify are in the Target repository, under that repository's Coding standards, `Pre-review check:` line, and Verify skill.
- Its landing commit goes on the Target repository's base branch.
- It pushes that branch, unless the Target repository's `AGENTS.md` or `CLAUDE.md` says implement runs do not push, or the Target repository has no remote.

The landing commit carries the closing reference in the form that reaches the Issue from another repository: `Closes <owner>/<repo>#<n>` on GitHub, and the same smart-commit line on Jira. The Issue's own repository gets no commit of any kind, and its working tree stays as it was. The claim goes through the Tracker, as today, and writes nothing to that repository.

The run halts before it claims the Issue or creates a worktree when the `Repository:` path is missing, is not a git repository, is the Issue's own repository or a worktree of it, or has a detached HEAD. The halt message names the path and the reason.

The Issue stays open, and the run's last lines say why, when:

- The run pushes nothing, because of the no-push line or no remote, or because the push failed.
- On GitHub, the Target repository's base branch is not its default branch. The landing commit still carries the closing reference, and the last lines say GitHub closes the Issue only when that commit reaches the default branch.
- The Tracker ref gives no closing reference for a commit in another repository, which is always the case for the local Markdown Tracker. The run's last lines name the Issue for you to close by hand.

You resume a halted run the same way you start it: `/implement` with the Issue, from the Issue's own repository. The run reads the `Repository:` line again and finds its worktree, branch, and run folder in the Target repository.

A Spec with no `Repository:` line runs as today. A Spec has a `Repository:` line only when its whole change is in one other repository, so that includes a Spec that changes files in both repositories, which keeps today's rule: its work in the other repository goes on an unpushed branch named after the run, and the final report names it.

## How to Verify It

Every step below runs in scratch repositories through the `verify` project skill, which drives this checkout's skills in a headless session. Each uses two sibling scratch repositories, `a` and `b`. Each has a bare repository as `origin`, and `a` uses the local Markdown Tracker.

1. In `a`, file a local Issue whose Spec says `Repository: ../b` and asks for one new file in `b`. Run `/implement` with that Issue from `a`. The new file is in one commit on `b`'s current branch (changes), and `b`'s `origin` has that commit (changes). `b` has no run worktree or run branch left (changes). `a` has no new commit, and its working tree is as it was (already true). The run's last lines name the landing commit in `b` and the push, and tell you to close the Issue by hand (changes). This proves stories 1, 2, 5, 8, 10, 14, and 16.
2. Repeat step 1 with a line in `b`'s `AGENTS.md` saying implement runs do not push. The commit lands on `b`'s branch (changes), `b`'s `origin` does not have it (changes), and the run's last lines name the `AGENTS.md` line as the reason (changes). This proves story 7.
3. Repeat step 1 with `Repository: ../missing`. The run stops before any worktree exists, in `a` or anywhere else (changes), and the message names `../missing` and says it is not a git repository (changes). This proves stories 11 and 12.
4. Repeat step 1 with `b` on a detached HEAD. The run halts before any worktree exists (changes), and says that `b` has a detached HEAD (changes). This proves stories 11 and 12.
5. Repeat step 1 with a `Pre-review check:` line in `b`'s `AGENTS.md` that appends `b` to a log file outside both repositories, and one in `a`'s that appends `a`. After the run, the log holds `b` and no `a` (changes). This proves story 6.
6. Start step 1 again, but stop the session after the Planner has committed its Implementation steps in `b`'s run worktree. Run `/implement` with the same Issue from `a`. The run resumes in `b`'s run worktree (changes) and lands as in step 1 (changes), with no second worktree created (changes). This proves story 13.
7. Run step 1 with a Spec that has no `Repository:` line and changes one file in `a` and one in `b` by absolute path. The run behaves as today: it lands in `a` (already true), and the change in `b` sits on an unpushed branch named after the run (already true), named in the final report (already true). This proves story 15.

## User Stories

1. As a maintainer with an Issue in one repository whose change belongs in another, I want `/implement` to build it in that other repository, so that I do not have to run the loop by hand.
2. As a maintainer, I want to start that run from the repository whose Tracker holds the Issue, so that the run claims the Issue where it lives.
3. As a maintainer, I want the Spec to name the Target repository on one line, so that I can see before the run starts where it will commit and push.
4. As a maintainer writing a Spec with `/grill-with-docs` or `/triage`, I want `/to-spec` to write the `Repository:` line when the whole change is elsewhere, so that I do not have to remember to add it.
5. As a maintainer, I want the run to use the Target repository's current branch as its base branch, so that it lands on the branch I chose there.
6. As a maintainer, I want the run to follow the Target repository's Coding standards, `Pre-review check:` line, and Verify skill, so that the change is held to the rules of the code it changes.
7. As a maintainer of a repository where a push deploys, I want that repository's no-push line to stop a run started from another repository, so that nothing deploys unattended.
8. As a maintainer, I want a run with a Target repository to push like any other run, so that its Issue closes without me coming back.
9. As a maintainer using GitHub Issues, I want the landing commit to carry `Closes <owner>/<repo>#<n>`, so that GitHub closes the Issue in the other repository.
10. As a maintainer using the local Markdown Tracker, I want the run to tell me to close the Issue by hand, so that I know it is still open.
11. As a maintainer, I want the run to halt before creating a worktree when the `Repository:` path is wrong, so that nothing is left half built.
12. As a maintainer, I want the halt message to name the path and what is wrong with it, so that I can fix the Spec.
13. As a maintainer, I want to resume a halted run from the Issue's own repository, so that I start and resume the same way.
14. As a maintainer, I want the Issue's own repository left untouched by such a run, so that no empty or stray commit lands there.
15. As a maintainer, I want a Spec that changes both repositories to behave as today, so that this change does not move anything I did not ask for.
16. As a maintainer of a repository set up before this change, I want the run's last lines to tell me when my Tracker ref has no cross-repository closing reference, so that I know to close the Issue or add the line.
17. As an agent in the run, I want the Target repository treated as the run's repository, so that the rules about "another repository" and stray paths point at the right checkout.

## Implementation Decisions

- **`/implement`, step 1.** Right after reading the Issue, before deriving `<base>`, the blocker check, and the claim, the run reads the first line of the Spec's Implementation Decisions. It is a Target repository's line only when it starts `Repository:`. With one, it resolves the path against the root of the original directory's repository and checks it: it exists, it is a git repository, its common git directory differs from the original repository's, and `git branch --show-current` there is not empty. A failed check halts the run, naming the path and the failed check, before the claim and before any worktree, branch, or run folder exists in either repository. So a bad path leaves no claim behind. With a good path, `<base>` is read in the Target repository, the blocker check follows, and then the claim happens in the original directory through its Tracker ref, as today. Only the same git directory is refused: a second clone of the Issue's own repository is a separate checkout and passes.
- **The Target repository's checkout stands in for the original directory** for every later step: `<base>` is read there, the worktree is opened from there, in-flight detection (`git worktree list`, branch `<slug>`, `.agents/runs/<slug>/`) looks there, `<precheck>` and `<standards>` are found there, the land's return step and `git merge --ff-only <landing>` run there, and the push runs from there. Write this once, as a short section such as "Target repository", that names what moves and what stays. Do not thread a new placeholder through every step. Only the Tracker stays with the original directory: claim, Issue read, closing reference, and the blocker check's Tracker reads.
- **Plain commands.** The session moves its working directory to the Target repository's checkout before step 1's worktree work, so every later command stays plain, as the Coding standards' Hosts section requires. A host that refuses the move is a halt that says so.
- **Blocker check.** "`<base>` already holds the blocker's closing reference" searches the Target repository's `<base>`, for the closing reference in either form the Tracker ref gives.
- **The landing commit.** With a Target repository, the body's closing reference is the Tracker ref's form for a commit in another repository. A ref that gives none puts no closing reference in the message, and the final report names the Issue to close, as it does today for a ref with no closing reference. On the local Markdown Tracker the landing commit also does not delete or change the Issue's file, which sits in the Issue's own repository. Step 4's branch-delete check then needs no excluded path for it.
- **The push.** The no-push line and `git remote` are read in the Target repository. The last lines' wording is unchanged, with the Target repository's path added.
- **Worktree waived** with a Target repository works in the Target repository's checkout.
- **"Work in another repository".** Add that a Spec with a `Repository:` line takes the Target repository section instead. With a Target repository, "another repository" means any repository other than the Target repository and the Issue's own.
- **Agents.** `agents/implementer.md`, `agents/planner.md`, `agents/verifier.md`, and `skills/implement/STEPS.md` need no new rule, since they already work in the worktree they are given. Check that their "another repository" sentence and the Implementer's stray-path rule still read right when the worktree is in the Target repository, and change them only if they do not.
- **Tracker templates.** `skills/setup/GITHUB.md` gains, next to Closing reference, the form for a commit in another repository: `Closes <owner>/<repo>#<n>`, with `<owner>/<repo>` from its Settings. `skills/setup/JIRA.md` says its smart-commit line is the same from any repository Jira is connected to. `skills/setup/LOCAL.md` says there is none. This repository's own `.agents/refs/tracker.md` gains the GitHub line too. Repositories set up earlier keep their refs as they are. Their runs fall back to the final report, per the landing-commit decision above.
- **`/to-spec`.** Its template's Implementation Decisions gets one instruction: when the settled design puts the whole change in one other repository, the first line is `Repository: <path>`, relative to the root of the Issue's own repository. Otherwise, no such line.
- **Glossary and ADR.** `CONTEXT.md` already defines **Target repository**. ADR-0028 already says the push rule covers it. Both were committed with this Spec.
- **`/hillclimb`** is unchanged: a Hillclimb has no Spec, so it has no `Repository:` line. The copied-passages rule in the Coding standards does not apply, because no copied passage changes wording.

## Testing Decisions

- This repository has no test suite. Its checks are the Verification steps above, run by the `verify` project skill in scratch repositories. The Implementer runs every one of them itself before it reports, and the Verifier runs them again. No step is left for a person.
- A good check drives `/implement` from the outside, as a user does, and reads the result from git in both scratch repositories: commits on each branch, the bare `origin`'s refs, and `git worktree list`. It never reads the run's own report as proof that something happened.
- Step 7 is the guard that the "both repositories" case did not move. Step 3 and step 4 prove nothing is created before the halt, by listing worktrees and branches in both repositories.
- GitHub's cross-repository close cannot run in a scratch repository. The check for it is a `grep` for `Closes <owner>/<repo>#<n>` in `skills/setup/GITHUB.md` and in this repository's Tracker ref, plus step 1's landing commit message, read in a variant of step 1 that uses a stub Tracker ref copied from the GitHub template with its `gh` operations replaced by local no-ops.
- Prior art: the earlier `/implement` changes verified with the `verify` skill, such as the base-check reuse that landed in `88c1402`.

## Out of Scope

- A Spec that changes files in both repositories. It keeps today's unpushed branch in the other repository.
- Adding the cross-repository closing reference to Tracker refs that repositories already copied. Their owners add the line, and until then the run's last lines name the Issue to close.
- `/hillclimb` and `/prototype` working in a Target repository.
- `/validate-spec` checking that the `Repository:` path exists. The run's own halt covers a wrong path.

## Further Notes

- Decided in a `/grill-with-docs` session on 2026-12-04, from Issue #88 and its triage comment.
- ADR-0028 records why the push to a Target repository is allowed.

Tried 2026-12-04 on master at 88c1402d124dfb767e9ad2f19bdf012f4453a36d:

- Verification step 1: `a` has no new commit, and its working tree is as it was: not run: needs a paid call
- Verification step 7: it lands in `a`: not run: needs a paid call
- Verification step 7: the change in `b` sits on an unpushed branch named after the run: not run: needs a paid call
- Verification step 7: named in the final report: not run: needs a paid call
- Claim: GitHub closes an Issue in another repository from `Closes <owner>/<repo>#<n>` in a commit that reaches the default branch: not run: needs a live system
- Claim: Jira's smart-commit line is the same from any repository Jira is connected to: not run: needs a live system

