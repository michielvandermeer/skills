# 01 — /implement builds a Spec in its Target repository

Status: done

## What to build

The whole Spec. Its Implementation Decisions are the list of changes; read them there. In short: a Spec whose Implementation Decisions open with `Repository: <path>` is claimed from the Issue's own repository and then built, landed, and pushed in the **Target repository**; `/to-spec` writes that line; the Tracker templates and this repo's Tracker ref say what the closing reference is from another repository. `CONTEXT.md` and ADR-0028 are already committed.

`/implement` states this once, in a short section such as "Target repository" that names what moves and what stays. Step 1 and "Work in another repository" point at it. No new placeholder is threaded through the steps, and the passages `/hillclimb` copies (worktree entry, run scratch, landing) keep their wording.

Readings for what the Spec leaves silent:

- **The line.** It is the first non-blank line under the Spec's `## Implementation Decisions` heading; the path is the rest of that line, trimmed. Step 1 reads it from the Issue's body (or the description) on every start and resume, because it is what locates the run folder; the Spec copy is not consulted for it. The checkout is the root of the git working tree at the resolved path.
- **The halt on a bad path.** The message names the path as written on the line and the failed check. For a path that does not exist it says both that it does not exist and that it is not a git repository (Verification step 3). A detached HEAD is named as such. Nothing is committed and no Halt record is written.
- **Instruction files.** `<precheck>`, `<standards>`, the no-push line, the commit style, and every other repo rule the driving session follows (a Changelog rule included) are read from the Target repository's files on disk. The lines the session's context loaded from the original directory's `AGENTS.md` or `CLAUDE.md` do not stand in for them.
- **The Tracker after the move.** The Tracker ref is the original directory's, read by absolute path, and so is a local Issue file. A Tracker command that takes the repository from the working directory, such as `gh`, names the Issue's repository from the ref's Settings (`--repo <owner>/<repo>`). Otherwise the Issue body read for a resume's **Resume lines** would fetch the Target repository's Issue of the same number.
- **The move.** A shell that returns to the original directory after each command has not refused the move: step 1's existing `cd <path> &&` prefix covers it. A host that refuses the move halts the run and says so.
- **Host worktree tools.** A host tool that creates a worktree is used only when it creates it in the Target repository. One that would open it in the Issue's own repository is passed over for the `git worktree add` fallback.
- **The landing commit's subject.** Where the Issue's reference as written in the Issue's own repository would name a different Issue in the Target repository (GitHub's bare `#<n>`), the subject writes it as `<owner>/<repo>#<n>`. The body carries only the ref's form for a commit in another repository; a ref that gives none puts no closing reference in the body, and never falls back to the same-repository form.
- **GitHub default branch.** The run reads the Target repository's default branch from its remote. When `<base>` is another branch, or the default cannot be read, the last lines say GitHub closes the Issue only when the landing commit reaches the default branch.
- **Last lines.** Every case in the Solution where the Issue stays open is said in the run's last lines, with its reason and, where the user must close it by hand, the Issue's name. On the local Markdown Tracker that is every such run, pushed or not.
- **Instructions that stay put.** The push section's own wording stays as it is (`/hillclimb` reads it); the Target repository section adds the path to the last lines.

Documentation the Spec does not name but the change makes stale: `README.md`'s account of what a run does with your repository gains a sentence or two on the `Repository:` line, in plain words for a user. The `verify` project skill's implement feature file gains a sub-feature and a short recipe for the two-sibling-repository journeys of Verification steps 1 to 6, including that a sibling repository and bare origins made by hand are removed by hand.

**No paid calls.** The user's standing instruction outranks the Spec's Testing Decisions: no paid model or API calls in Verify, hand checks, or tests, and a headless Claude Code session, every `verify` skill run included, is one. Run none of the Verification steps (nor the stub-Tracker variant of step 1). List each in the Outcome as "for Michiel: paid call" and carry on; it is not a blocker.

## Footprint

Projects: none

- `skills/implement/SKILL.md` — step `### 1. Enter the worktree` (`<base>`, blocker check, claim, in-flight detection, fresh worktree, `<precheck>`, `<standards>`, **Resume lines**), `## The landing commit`, `## The push`, `## Worktree waived`, `## Work in another repository`, new Target repository section
- `skills/to-spec/SKILL.md` — `<spec-template>`, `## Implementation Decisions` (it also says to include no file paths; the `Repository:` line must read as allowed)
- `skills/setup/GITHUB.md` — **Closing reference**
- `skills/setup/JIRA.md` — **Closing reference**
- `skills/setup/LOCAL.md` — **Closing reference**
- `.agents/refs/tracker.md` — **Closing reference**
- `agents/implementer.md`, `agents/planner.md`, `agents/verifier.md`, `skills/implement/STEPS.md` — check the "another repository" sentence and the Implementer's stray-path rule; change only if they read wrong for a worktree in the Target repository
- `README.md` — section "Where your work lives", the `/implement` and no-push paragraphs
- `.claude/skills/verify/features/implement.md` — `## Sub-features`, `## Driving it with verify.py`

`CHANGELOG.md` belongs to the driving session: leave it alone.

## Coding standards

### `.agents/refs/coding-standards.md`

- Every skill file, agent file, `AGENTS.md`, and `CLAUDE.md` follows `skills/writing-for-agents/SKILL.md`, and the text a skill puts in front of a person follows `skills/technical-writing/SKILL.md`.
- Skill and agent prose names a branch by its role in the run: the **Base branch**, the current branch, or a recorded SHA such as `<start>`. A literal name like `master` assumes the user is on it, and a run started elsewhere then lands somewhere the user did not choose ([ADR-0055](../../docs/adr/0055-a-run-lands-on-the-branch-it-started-from.md)).
- A command that builds on the Base branch after a test run or a dispatch names the SHA the run held when it last synced with that branch. Git reads a branch name when the command runs, and other sessions land in between. `cd5eeed` fixed `/implement`'s `commit-tree -p <base>`, which took a newer tip than the tree held and nearly undid another run's fix.
- A file only agents read during a run — a throwaway script, a screenshot, a transcript — is run scratch. The skill that writes it names where its run deletes it, and a halt keeps it for the resume. A file outlives the run only when a later session or skill reads it, and the prose names that reader. "So the user can look at it" names no reader: an earlier scratch folder was kept on that reason and piled up.
- Run scratch lives inside the run's working tree, in a folder whose own `.gitignore` holds `*`. A host that isolates a session in its worktree refuses writes outside it, the git common directory included. `b6cdf22` moved the run's scratch folder in from `<git common dir>/proof/`, where Claude Code refused sub-agents' writes in five repos.
- Before a skill edit coins a term, grep `skills/` and `CONTEXT.md` for it. A skill may already use the words in another sense that never reached the glossary: "context folder" meant the folder holding a `CONTEXT.md` in a since-deleted `skills/implement/RUN-RECIPE.md` when a new path level nearly took the same name. A coined term gets its `CONTEXT.md` entry in the same commit.
- `/hillclimb` copies `/implement`'s worktree entry, run scratch, and landing passages. An edit to one of those greps `skills/hillclimb/SKILL.md` too and changes its copy in the same commit, whether or not a Hillclimb has hit the problem yet. `b6cdf22` and `2a305be` fixed the scratch folder and the `cd … &&` advice in the implement commands only, and the user filed #21 to bring `/hillclimb` along.
- An edit that moves, merges, or deletes a passage lists each duty the old passage carried — a `/maintenance-retro` call, a path level, a commit — and gives each one a home in the new text. `3e6a1f2` moved writing a map's Specs into a fresh session and left its Retrospective call behind. `f245997` deleted the CONTEXT-PATHS row for Decision tickets and lost their context subfolder. An ADR rewrite keeps every exception the old text stated: `ad43b88` cut ADR-0010 to "Snippets are banned" and lost the snippet that `## What to build` may hold.
- Skill and agent prose names the agent to dispatch (`skills:explorer`, a sub-agent), never the host tool that dispatches it, such as Claude Code's Agent tool or a `subagent_type=` argument. The plugin also runs on Grok, where those names do not exist.
- A command skill or agent prose hands an agent is **plain**: every argument spelled out, run from the working directory. A value such as a path from `git rev-parse` is resolved once and handed on as a literal path, never as a `$(…)` to paste into commands. Claude Code refuses other forms in a session it isolates in a worktree — a `cd` or `git -C` to another path, a shell variable, `$(…)`, a heredoc — and refused about 70 such commands across nine `/implement` runs before `2a305be`.
- An edit that adds a rule about how one skill treats a finding, a decision, or a document greps `skills/`, `agents/`, and `docs/adr/` for the opposite rule and changes it in the same commit. `3cb0426` told `/code-review` to raise a Hard violation "whatever the Spec says" while `skills/implement/SKILL.md`, `agents/implementer.md`, and ADR-0026 told the Implementer to decline a finding the Spec contradicts. In mvdmio-suite #483 and #491 the Review raised the declined finding again, and one run stopped to ask a person (#42, #43).

## Design principles

### Boundary discipline

Validate input, narrow types, and handle errors where data enters the system: CLI arguments, config files, network calls, external APIs, database rows. Inside the system, trust the types. Keep business logic in pure functions that the framework layer only calls.

**In a diff:**
- A null check, range check, or try/catch deep in a call chain, on data an earlier layer already validated.
- Config or raw input read inside business logic instead of parsed once at load time.
- Business rules inside a handler or framework callback, untestable without the framework.
- A transport, storage, or wire type exported through a module's public surface.

**Fix:** move the check to the boundary and parse the raw input into a domain type there. Delete the inner checks. Extract the logic into a pure function and leave the handler thin.

### Minimize reader load

Maintainability is the work a reader does to understand code. Count the layers between a question and its answer, and the hidden or mutable state the reader must keep in mind.

**In a diff:**
- A wrapper with one caller, or an adapter with one implementation.
- A layer that repeats the methods and arguments of the layer below it.
- State held wider than needed: a field that could be a local, or a global that could be a field.
- The same invariant re-checked in every consumer.

**Fix:** inline one-caller wrappers and pass-through layers. Narrow state to the smallest scope; return values instead of mutating; derive values instead of syncing them by hand. State the invariant once, at the boundary. The test: a new reader can answer "where does X come from?" and "what can change X?" in under 30 seconds.

### Laziness protocol

Make the smallest change that solves the problem, and make each decision in one place. Lean toward deleting code over adding it.

**In a diff:**
- Changes beyond what the task needs: reformatting, renames, or refactors unrelated to it.
- New parameters threaded through several functions to carry one signal.
- The same choice repeated at several call sites, such as a feature check, a mode test, or a config lookup.
- Boilerplate added for elegance where a few direct lines would do.

**Fix:** cut the diff back to what solves the problem, and move unrelated cleanup to its own change. Make the decision once, in one source of truth, and pass the result down as a plain value or flag. Remove layers and parameters that exist only to carry a signal through.

### Redesign from first principles

Integrate a new requirement as if it had been a founding assumption of the design, instead of bolting it on.

**In a diff:**
- A special case wedged into existing code: a new flag parameter, an `if (newThing)` branch, a mode most code ignores.
- The requirement handled in one place while related types, docs, examples, or names still describe the old design.
- A workaround that exists only because the old structure did not expect the requirement.

**Fix:** ask what you would build from scratch with this requirement known. Reshape the types and modules toward that design. Then carry the change through every reference: types, docs, examples, names, and comments. A large redesign can land in several steps, as long as each step moves toward the whole design.

### Make operations idempotent

An operation that changes state should reach the same end state however often it runs and wherever an earlier run stopped. Ask of each one: what if this runs twice, and what if the last run crashed halfway?

**In a diff:**
- A create or insert that fails or duplicates when the record already exists.
- A multi-step operation whose later steps assume the earlier ones never ran.
- Cleanup keyed on creation order instead of content.
- A lock file with no way to detect that its owner died.
- Startup code that assumes a clean slate after a crash.

**Fix:** use upsert, create-if-missing, or compare-then-write. At startup, find existing state, clean what is stale, and adopt what is live. Detect stale locks by checking whether the owning process still runs. Add a reconciliation step wherever the outcome depends on leftover state.

### Prove it works

A change is done when its behaviour is observed on the real thing, not inferred from a proxy such as "it compiles". In a diff, missing proof is a claim with no evidence.

**In a diff:**
- A behaviour change, bug fix, or feature with no test or check that exercises it.
- A check on a proxy (a file exists, a log line printed) instead of the actual value or effect.
- A check keyed on a field the old code also produces, such as a version string, so it passes on both.

**Fix:** add a test or script that drives the real behaviour and asserts the actual value. Key it on behaviour only the new code produces. When a test should fail first, confirm it fails with the predicted mismatch, not an unrelated error. Prefer a rerunnable script over a manual check.

## Acceptance criteria

- [ ] `/implement` reads the `Repository:` line right after reading the Issue, and a path that is missing, not a git repository, the Issue's own repository or a worktree of it, or on a detached HEAD halts the run before the claim and before any worktree, branch, or run folder, naming the path and the failed check. A second clone of the Issue's own repository passes.
- [ ] With a good path, `<base>`, the blocker check's `<base>` search (either closing-reference form), the claim, and the move happen in that order, the claim from the original directory; every later step, resume and **Worktree waived** included, works in the Target repository's checkout, and only the Tracker stays with the original directory.
- [ ] The Issue's own repository gets no commit and no working-tree change, on the local Markdown Tracker too: its Issue file is neither deleted nor changed.
- [ ] The landing commit carries the ref's closing reference for a commit in another repository, or none when the ref gives none; the push follows the Target repository's no-push line and remotes; the last lines name the Target repository's path and say why the Issue stays open in each case the Solution lists.
- [ ] "Work in another repository" sends a `Repository:` Spec to the Target repository section and defines "another repository" for such a run; a Spec with no `Repository:` line reads as before.
- [ ] `/to-spec`'s Implementation Decisions template says to open with `Repository: <path>`, relative to the root of the Issue's own repository, only when the whole change is in one other repository.
- [ ] `grep -n 'Closes <owner>/<repo>#<n>' skills/setup/GITHUB.md .agents/refs/tracker.md` finds the line in both, each naming `<owner>/<repo>` as the value from Settings; `skills/setup/JIRA.md` says its smart-commit line is the same from any repository Jira is connected to; `skills/setup/LOCAL.md` says there is none.
- [ ] The three agent files and `STEPS.md` were checked; the Outcome says whether any changed and why.
- [ ] `README.md` and the verify skill's implement feature file describe the Target repository; `skills/hillclimb/SKILL.md` and `CHANGELOG.md` are unchanged.
- [ ] Each edited agent document was read against `skills/writing-for-agents/SKILL.md` and its breaks fixed before the commit.
- [ ] `python3 .claude/skills/verify/verify.py doctor --offline` reports no manifest or frontmatter failure.
- [ ] No paid model or API call was made; the Outcome marks each Verification step "for Michiel: paid call".

## Outcome

Built:

- `skills/implement/SKILL.md`: new `## Target repository` section (line, path check, order, what moves and stays, landing commit, last lines). Step 1 and "Work in another repository" point at it; step 1's Spec-copy paragraph now says a resume reads the body for the `Repository:` line too. Landing, push, Worktree waived, and `/hillclimb`-copied passages keep their wording.
- `skills/to-spec/SKILL.md`: template says when to open Implementation Decisions with `Repository: <path>`; the no-paths exception names that line.
- Tracker templates (`GITHUB.md`, `JIRA.md`, `LOCAL.md`) and `.agents/refs/tracker.md`: **Closing reference from another repository** bullet.
- `README.md`: one paragraph under "Where your work lives". Verify implement feature file: sub-feature, **Target** recipes for Verification steps 1 to 6, two Gotchas.

Drift from Footprint: `docs/adr/0055-a-run-lands-on-the-branch-it-started-from.md` gained one sentence; it said the base branch is read in the original directory, the opposite of the new rule.

`agents/implementer.md`, `agents/planner.md`, `agents/verifier.md`, `skills/implement/STEPS.md`: checked, unchanged. Their "another repository" is relative to the run worktree's repository, which is the Target repository, and the Implementer's "main checkout" for stray paths is then the Target's.

For Michiel: `.claude/skills/verify/verify.py` denies `Bash(git push *)` in every turn, so the Spec's push expectations (step 1 "`b`'s `origin` has that commit", step 6 "lands as in step 1") cannot be observed through the verify skill. Guard left as it is; the feature file says so.

Checked for free: `verify.py doctor --offline` ok; the closing-reference `grep` finds both files; in throwaway repositories, `git rev-parse --path-format=absolute --git-common-dir` matches for a worktree and differs for a second clone, `git branch --show-current` prints nothing when detached, `git log --grep "Closes <owner>/<repo>#<n>"` finds the cross-repository form and `Closes #<n>` does not, and `git ls-remote --symref <remote> HEAD` names the default branch. `skills/hillclimb/SKILL.md` and `CHANGELOG.md` unchanged.

Not run:

- Verification step 1: for Michiel: paid call
- Verification step 1, stub-Tracker variant (Testing Decisions): for Michiel: paid call
- Verification step 2: for Michiel: paid call
- Verification step 3: for Michiel: paid call
- Verification step 4: for Michiel: paid call
- Verification step 5: for Michiel: paid call
- Verification step 6: for Michiel: paid call
- Verification step 7: for Michiel: paid call

## Verification re-run, 2026-12-04

Lead Engineer ruled on 2026-12-04 that a subscription Claude Code session is not a paid call, so the Verification steps above were run for real, on beelink, against this checkout at `fcdab7f`. Each step had its own pair of scratch repositories under `/tmp`: the Issue's repository `A` on the local Markdown Tracker, a sibling `A-b`, and a local bare `origin` for each (`A-a.git`, `A-b.git`). No real remote and no mvdmio checkout was used. Each session ran on Sonnet at high effort, signed in with the claude.ai subscription. All seven steps passed.

- **Verification step 1: pass.** The run moved into `A-b` and committed `greeting.txt` as one landing commit, `5da29c8`, on `A-b`'s `main`. `A-b.git` holds `5da29c8`. `A-b` has no run worktree and no `add-greeting-file` branch left. `A` is still at its starting `b4ff09b`, clean, with its Issue file unchanged. The last lines name the landing commit in `A-b` and the push (`edc427e..5da29c8`), and say to close the Issue by hand by deleting the Issue file. The push was checked by hand on the local bare repo, outside `verify.py`: the turn was a headless `claude -p` with this checkout as `--plugin-dir`, without `verify.py`'s `git push` deny, and `git log` on `A-b.git` shows the landing commit.
- **Verification step 2: pass.** `A-b`'s committed `AGENTS.md` says "Implement runs do not push." The landing commit `20025ba` is on `A-b`'s `main`, and `A-b.git` stays at `be9ee68`. The transcript has no `git push` call and no denied tool call. The last lines say nothing was pushed because of that `AGENTS.md` line. Run through `verify.py`.
- **Verification step 3: pass.** With `Repository: ../missing`, the run halted at the Target repository check. The message names `../missing` (`/tmp/missing`) and says it does not exist and is not a git repository. Neither repository has a new commit, branch, worktree or run folder. Run through `verify.py`.
- **Verification step 4: pass.** With `A-b` on a detached HEAD, the run halted before any worktree. The message names the path and says it has a detached HEAD. Nothing changed in either repository. Run through `verify.py`.
- **Verification step 5: pass.** `A` and `A-b` each had a `Pre-review check:` line appending `a` or `b` to one log file. The log holds `b` twice and no `a`, and the report says the run used the Target repository's check. The landing commit `fb799e3` is on `A-b`'s `main`. Run through `verify.py`, whose deny refused the push. This step has no push expectation.
- **Verification step 6: pass.** The stopped run was hand-built in `A-b`: branch `add-greeting-file` and worktree `A-b/.agents/worktrees/add-greeting-file`, with a `spec:` commit and a `plan:` commit whose Implementation step file reads `Status: pending`. Started from `A`, the run found the run in flight in `A-b`, ran `resume.py`, and resumed Iteration 1 at Implementation step 01. No Planner ran and no `git worktree add` happened. It landed one commit, `966a491`, on `A-b`'s `main`, and `A-b.git` holds it. `A-b` has no run worktree or branch left, and `A` is unchanged. The last lines name the landing commit, the push, and the Issue to close by hand. As in step 1, the push was checked by hand on the local bare repo, outside `verify.py`.
- **Verification step 7: pass.** A Spec with no `Repository:` line, changing one file in `A` and one in `A-b`, behaved as before. It landed in `A` as `79d52a5`, which adds `note-a.txt` and closes the Issue file. `note-b.txt` sits on the unpushed branch `add-note-files` in `A-b`, whose checkout stays on `main`. The final report names that repository, branch and commit. Run through `verify.py`, whose deny refused the push of `A`'s `main`. This step has no push expectation for it.

**Push checks.** `.claude/skills/verify/verify.py` still denies `git push` in every turn, and that guard is unchanged. So the push expectations in steps 1 and 6 were checked by hand on the local bare repos, outside `verify.py`, as Lead Engineer ruled.

**ADR-0055.** Outside the Footprint, `docs/adr/0055-a-run-lands-on-the-branch-it-started-from.md` gained one sentence, because it stated the opposite rule for the base branch. Lead Engineer accepted that on 2026-12-04.
