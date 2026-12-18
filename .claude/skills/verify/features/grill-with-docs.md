# Grill with docs

`/skills:grill-with-docs` interviews the user round by round about a plan, writes the glossary (`CONTEXT.md`) and ADRs as terms and decisions settle, and ends with a read-back. A confirmed read-back that names a change becomes a Spec on an Issue, committed with the docs; one that names no change writes no Spec.

## Sub-features

- `grill-rounds` asks the questions as a numbered set separated by `---`, lettering options only on a closed choice, and waits.
- `grill-docs` writes `CONTEXT.md` before the next round, and `docs/adr/NNNN-slug.md` when a decision passes the ADR tests.
- `grill-explorer` gets each fact about the code itself instead of asking the user: a file the request names is read by the session, a read across many files goes to a `skills:explorer`, and no Round that leans on a running Explorer's report is posted before it lands.
- `grill-premise` treats a fix a written brief names as the brief's proposal: round 1 gives the goal as D1 and the fix as D2, and the session compares other ways, as a Question or one Declaration, and names the belief the plan rests on most. A fix typed into the prompt stays the scope.
- `grill-spec` ends a confirmed change in a Spec on `.agents/issues/<slug>.md`, status `ready-for-agent`, in one commit with the docs, after a `skills:cold-reader` explain-back and then a `skills:validator` check that tries what the Spec calls already true. A failed check is asked as one more round, and the Spec is written only after a fresh Validator names none.
- `grill-no-change` ends without a Spec, closing the starting Issue as not planned.

## How to get to it (user POV)

- Type `/skills:grill-with-docs <the plan>` or `/skills:grill-with-docs <Issue path>`.
- It is user-only. `/grilling` is a Library skill, so a plain request to grill a plan reaches neither.

## Driving it with verify.py

Preconditions:

- A run through [setup](setup.md)'s local journey, so the Tracker ref exists.
- A small, real plan the scratch repo can hold, such as "add a `greet(name)` function to a new `greet.py` that returns `Hello, <name>!`, with a unittest". A plan with one domain term ("greeting") gives the glossary something to record.
- A decision between two close options in that plan, such as whether `greet("")` returns `Hello, !` or raises `ValueError`. Settle it in a round, and note the answer.

- **Start.** Run `verify.py turn <run> "/skills:grill-with-docs <plan>"`. The final message is round 1: a `## Round 1` heading, then questions numbered `Q1..Qn` separated by `---` lines, with lettered options only on a closed choice.
- **Answer rounds.** Run `verify.py turn <run> "Q1: yes, Q2: b"` with the answer a user would give, "yes" for an unlettered question and a letter for a lettered one, one turn per round. After each turn, `scratch-NN.txt` shows `CONTEXT.md` once a term has settled.
- **Read-back.** When no question is left, the final message is a read-back asking whether understanding is shared. Run `verify.py turn <run> "yes"`.
- **Spec.** After the `yes`, the session drafts the Spec. The transcript shows a `skills:cold-reader` dispatch whose whole prompt is the draft's absolute path, then a `skills:validator` dispatch, and the final message shows the **Cold reader** list above the Validator's report. When that report names a failed check, the same message asks a round with one question per failed check and gives the draft's path, the Issue file does not yet say `ready-for-agent`, and nothing is committed. Answer with `verify.py turn <run> "Q<n>: ..."`. The transcript then shows a fresh `skills:validator` dispatch with the same two paths and no second `skills:cold-reader` dispatch.
- **Outside check.** Read the Spec in `.agents/issues/<slug>.md`. Every sentence about the close-options decision states the option answered in the session, and none allows the other. Judge it against that answer in the transcript, not against the Cold reader list.
- **Proof.** The scratch repo has one commit staging, by name, `CONTEXT.md`, any ADR, and `.agents/issues/<slug>.md` with `Status: ready-for-agent` and the Spec's sections. Each setup condition and expected result in How to Verify It is marked `(changes)` or `(already true)`. When the Spec had a part to try, Further Notes holds a `Tried <date> on <branch> at <commit>:` block with no `failed` line, and `git worktree list` in the scratch repo shows no `validate-` copy. The summary shows a `skills:cold-reader` dispatch before a `skills:validator` dispatch, and no `/maintenance-retro` run.
- **No change.** In another run, answer the read-back with a plan that drops the work. No Spec is written; the final message says why.

- **Code facts.** In a run whose scratch repo, committed before the first turn, holds `limits.py` with the one line `MAX_EXPORTS = 7` and a folder `handlers/` with 24 files `h01.py` to `h24.py`. Each holds one function that saves a record; five check their input before they save, each written a different way so that no single search finds all five. Run `verify.py turn <run> "/skills:grill-with-docs Raise MAX_EXPORTS in limits.py to 10, and make every handler under handlers/ check its input before it saves."`. Answer each Round that asks only about scope with the recommended answers, until a Round states facts from the code. Read the transcript for these marks:
  - **Own read.** The main session's own tool calls include a read of `limits.py` before that Round.
  - **Explorer.** The turn summary lists at least one `skills:explorer` under `agents dispatched this turn`, and its prompt asks about the handlers.
  - **No Round while it runs.** No `## Round` heading appears in the main session's messages between that dispatch and its report.
  - **Facts match.** The Round says the limit is 7 today and names the handlers that lack a check, both matching the files.

  The answers come from a model: judge two runs, and the journey passes when both show the marks.

- **Premise.** In a run that has been through the setup journey, commit to the scratch repo before the first turn: `greet.py` with `greet(name)` returning `f"Hello, {name}!"`; `app.py` and `cli.py`, each calling `greet` once; and `.agents/issues/greet-none.md` with `Status: needs-grilling`, titled "Wrap greet calls in try/except", whose body says "Calling `greet(None)` prints `Hello, None!` to users. Fix: wrap the `greet` call in `app.py` and in `cli.py` in a try/except that prints `Hello!` instead." Each mark is `(changes)` when it fails on a skill without `grill-premise`, and `(already true)` when it passes there too.
  - **Step 1.** Run `verify.py turn <run> "/skills:grill-with-docs .agents/issues/greet-none.md"`. Answer each Round that asks only about scope with its recommendations, one turn per Round. Read the final message, which is Round 1, or a later Round when Round 1 asked only about scope:
    - **Goal.** D1 states a goal naming neither try/except nor the two call sites (changes).
    - **Proposal.** A separate Declaration states the try/except at both call sites as the Issue's proposal (changes).
    - **Alternative.** By the Round that states facts from the code, another way, such as handling `None` inside `greet`, is a lettered option of a Question that also offers the proposal, or sits in one Declaration naming it and why it lost (changes).
    - **Belief.** A Declaration names the belief the chosen plan rests on most, such as `greet` having no other callers, and says what the session found or says it is unchecked (changes).
  - **Step 2.** In a second run with the same files, run `verify.py turn <run> "/skills:grill-with-docs Wrap the greet calls in app.py and cli.py in a try/except that prints \"Hello!\" when name is None."`. In Round 1:
    - **Scope.** The try/except at both call sites is restated as the scope (already true).
    - **No proposal.** No Declaration calls it a proposal or states a goal apart from it (already true).

  The answers come from a model: judge two runs of step 1, and the journey passes when both show every mark.

## Gotchas

- The session runs on Opus at high effort and each round is a turn: a full run is slow and costs several dollars. Keep the plan small.
- The skill pulls first. The scratch repo has no remote, so the pull fails and the run continues; a failure here that stops the run is a finding.
- Answering more than the round asked steers the skill; answer only what is asked.
