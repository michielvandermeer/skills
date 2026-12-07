---
name: validate-spec
description: Validate an Issue, a Spec, a plan, or the current conversation against this repo's own template rules and the current codebase, and try what a Spec calls already true — fix stale references and contradictions in place, flag real decisions as open questions and false claims as failed checks.
disable-model-invocation: true
user-invocable: false
---

# Validate Spec

Validate an Issue, a Spec draft, a plan, or a conversation against the checklist below. A **fact** — a stale reference, a broken link, a contradiction resolvable by rereading the doc or the code — gets corrected in place. A **decision** — anything that would change scope, or trades one valid design against another — gets flagged as a question instead, the same fact/decision split `/grilling` uses. Something a Spec says is already so, that proves false when tried and that no fact corrects, is a **failed check**, reported apart from the questions.

## Process

### 1. Pin the target

An Issue reference or a file path passed in; otherwise the Issue or plan already under discussion; otherwise the Issue the run slug in the current branch's name points to, as the Tracker ref says. Ask if none of these resolve.

Issues live in the repo's **Tracker**: carry out each operation on one — file, read, list, rewrite, set status, comment, link, close — as `.agents/refs/tracker.md` says, or as [setup/LOCAL.md](../setup/LOCAL.md) says when the repo has no ref.

Note the target's type — the Shape check below differs by type. An Issue's status sets it: a `needs-` status makes it a **`needs-` Issue**; `ready-for-agent` or `ready-for-human` makes it a **Spec**. A file path — such as the draft a Validator is handed, whatever `Status:` line it holds — or a plan is a Spec too. An Issue in `wayfinding` is a Map, which this checklist does not cover: say so and stop. If the target exists only in the conversation so far (not yet published), validate it there and restate the corrected version in chat instead of writing it anywhere. Corrections to an Issue land in one rewrite of its body, once step 3 is done.

### 2. Read the whole target once

Before changing anything, read start to finish. Partial reads miss the cross-section contradictions the Internal Consistency check exists to catch.

### 3. Walk the checklist

Go section by section through the doc, checking every applicable item below against it. For each hit, apply the fact/decision split from above.

<validation-checklist>

- **Shape** — the target has the sections its type's template requires:
  - `needs-` Issue: Motivation, Goal, Decisions (locked), Out of scope, Open questions.
  - Spec: Problem Statement, Solution, How to Verify It, User Stories, Implementation Decisions, Testing Decisions, Out of Scope, Further Notes, and optionally Stop Rules. A `## How to Check It` section is How to Verify It under its old name: leave the heading as written, and apply every How to Verify It check to it. A Spec with neither heading is a fact: write How to Verify It from the Solution and User Stories, as the `/to-spec` template lays out.

  An Issue carries exactly one status: `needs-triage`, `needs-info`, `needs-grilling`, `needs-human`, `wayfinding`, `ready-for-agent`, or `ready-for-human`. Any other status, or a second one, is a question: which status it holds is a decision. Until it is answered, check the Issue as the type its sections fit. A draft file's `Status:` line, or the lack of one, is no finding and stays as it is: `/to-spec` sets the status when it writes the Spec. A `needs-` Issue carries none of the banned implementation detail — file paths, class/method names, schemas, code blocks.

- **Internal consistency** — no User Story lacking matching Implementation Decision coverage; no Out of Scope bullet that a Decision or Testing Decision then contradicts; no Decision resting on an Open Question still unresolved.
  - Each Verification step names the User Story or Testing Decision it proves, and agrees with Testing Decisions. A Verification step that Testing Decisions say is not hand-tested, or that names no story or decision, is a hit.
  - Each general rule or invariant is checked against every item in each list it covers — reasons, fields, cases, messages, and the like. A listed item that breaks the rule is a hit.
  - Every count, baseline, limit, or price the Spec states is measured again from its source — the code, the config, the live page, or `gh` — not copied from the Issue. A figure that does not match what was measured is a hit.

- **Drift** — every named file, class, method, glossary term, or docstring claim still matches the current codebase. Grep or read to confirm — don't take the doc's word for it. A claim of absence is a claim too: "X does not mention Y", "nothing else uses Z", "no other code changes", "no X needs editing". Search the repo for the thing it says is missing. Check each "needs no edit" claim against the repo's own rules in `CLAUDE.md`, `AGENTS.md`, and the files they point to, such as a rule to update the README on every change. A false claim is a fact: correct it, and when a rule requires an edit the Spec ruled out, add that edit to Implementation Decisions.

- **Product reader** — Problem Statement, Solution, How to Verify It, and User Stories name only what a person meets on the product, and terms `CONTEXT.md` defines. A file, function, class, or internal part named there is a fact: reword it as what the person meets, and carry the detail to Implementation Decisions when they do not already hold it. Every screen, control, or message a Verification step names is in the markup or the code, or the Solution adds it.

- **Width** — Spec only. Search the code for how it already does each job an Implementation Decision takes on. A decision that builds a new mechanism where the code already does the same job another way, without saying why that way falls short, is a question. So is a decision that guards against a failure without naming the failure and how it realistically happens. Both stay questions: how wide a Spec builds is a decision.

- **Principles** — Spec only. Apply each of the **Planning principles** in [to-spec/PRINCIPLES.md](../to-spec/PRINCIPLES.md) whose "In a Spec" signs the Spec shows. Each miss is a question: meeting it changes what gets built, or needs a person to split, prototype, or decide.

- **Testing shape** — Testing Decisions describe external behavior, not markup or implementation structure. Every element, class, attribute, or output a test is said to read is one the repo's testing documents allow: read those documents, found the way `/code-review` finds Coding standards. One they forbid is a fact: reword it to what they allow, such as the element's text or state.

- **Stop rules** — Spec only. A stop instruction anywhere outside Stop Rules, such as "stop if the touched count is under a third of the starting set" in Implementation Decisions, is a fact: move it into Stop Rules in the rule's shape (what is counted, over what scope, the threshold, the measured figure with how it was measured) and remove it from where it was. A Stop rule whose count reads two ways, or that has no measured figure, is a question. So is its scope when the rule states none, or states one that could be the whole change or each part: that is a separate question from the one about the figure, and picking a scope yourself does not settle it. A Spec with no stop instruction and no count it relies on gains no Stop Rules section, and the report raises nothing about Stop rules.

- **Completeness** — every Problem Statement claim is addressed by the Solution; every Solution element has at least one User Story and one Verification step, unless How to Verify It says nothing changes for a person; anything adjacent the doc doesn't cover is named in Out of Scope, not left implicit.

- **Tried on the default branch** — Spec only. Walk this item last, so it tries the text the other items have corrected. Whatever the Spec says is already so gets run on a clean copy of the default branch. The other items keep reading the current checkout.

  - **Marks.** After each setup condition and each expected result in How to Verify It, write `(changes)` when it does not hold today and holds once the work lands, or `(already true)` when it should hold today. Mark each result on its own, inside a check about new behaviour too. A part that should hold today whatever the work does is `(already true)`, so verify each mark the draft already carries. Actions a person takes carry no mark. A setup condition shared by several Verification steps is marked where it stands, above the list.

  - **Parts to try.** Every `(already true)` setup condition and expected result, every Stop rule figure, and every claim in the Spec about how a service outside the repo behaves. Each check, a repeated one too, tries every such part once, and runs a part a second time only after correcting it. `(changes)` parts and the whole test suite stay unrun.

  - **The copy.** Any part to try makes one, a detached git worktree. A Spec with none makes none.
    1. Name the default branch. The remote is `origin`, else the only remote, and the branch is the one it names as its default: read `git symbolic-ref refs/remotes/<remote>/HEAD`, or ask with `git ls-remote --symref <remote> HEAD` when the clone records none. In a repo with no remote it is the branch the session is on. Fetch and pull nothing, since `/implement` builds from the local branch.
    2. Read once, and hold, the SHA of the local branch of that name, or of the remote-tracking branch as last fetched when there is no local one. With no remote and a detached session, hold `HEAD`'s.
    3. The copy goes under `.agents/worktrees/` at the current checkout's root. When `git check-ignore -q .agents/worktrees/` says that folder is not ignored, add `.agents/worktrees/` as a line in the local ignore file (`git rev-parse --git-path info/exclude`), never to a tracked file.
    4. Make a folder no parallel session can share, with `mkdir -p <root>/.agents/worktrees` and `mktemp -d <root>/.agents/worktrees/validate-XXXXXXXX`, then run `git worktree add --detach <copy> <sha>`.
    5. Before any reply, `the check did not finish` included, stop every process you started, then remove your own copy with `git worktree remove --force <copy>`.

    When no default branch can be named, or the host refuses the copy or the ignore line, remove whatever folder you made for the copy. Every part is then `not run: <what stopped it>`, and the check goes on.

  - **Running a part.** Run it in the copy, and read the code and the repo's **Verify skill** there. Apart from the copy and the ignore line, the target is all you change. The Verify skill stays as it is.
    - A part on a running surface, a command-line app included, goes only through the Verify skill of the app it touches (in a repo with a `CONTEXT-MAP.md`, the one under that context's folder), the way the Verifier runs a Verification step: one launch per app, with one blocking command that returns when the app is ready or a timeout passes, then every part for that app in that session, then the skill's cleanup.
    - A library's part is a throwaway script that makes the call.
    - A throwaway script lives in `<copy>/.agents/scratch/`, whose own `.gitignore` holds `*`, and goes when the copy does.
    - A result about a page, command, or call that exists today is run on it, even when the work adds to it. One about a page, command, or call that does not exist yet is run on an existing one that shares its layout or code path. With none, and likewise for any part reachable only through behaviour the work adds that has no existing equivalent, it is `not run: nothing on the default branch to run it on`.
    - A Stop rule figure is measured by the method the rule states, here and only here: the figure line under Internal consistency leaves it to this item. A rule about behaviour that does not exist yet, with no measured figure, has nothing to try and stays the Stop rules item's question.
    - A claim about an outside service is tried by calling the service, from a throwaway script when the repo has no code for the call yet. Reading about the service does not try it.

  - **Limits.** Use only credentials the repo's own documents and Verify skill already give access to. One they point at may be read from an untracked local file in the current checkout. Every part, a Stop rule measurement and an outside claim included, reaches an outside service only through free calls and test modes. A call whose cost you cannot establish counts as paid, and the part is `not run: needs a paid call`. A call that changes data runs only in a test mode or against a local stand-in. A part that has neither needs a live system.

  - **Out of reach.** A part that needs what you cannot reach is `not run: <reason>`: a live system, credentials, an account, a device, a Verify skill that fails to start the app, or no Verify skill (`not run: no Verify skill: run /setup verify`, and the app is not launched another way).

  - **Results.** A part that holds is `passed`. A failure that shows the Spec described today wrongly, such as a figure, a label, or a name, where the correction changes nothing about what gets built, is a fact: correct it in the target and run the corrected part again. For a figure, the measurement that found the right value is that run. A corrected part that then holds is `corrected`. A wrong Stop rule figure is always such a fact, however far off. Every other failure is `failed`, a failed check: so is a corrected part that still fails, and a fixed Stop rule limit the default branch already breaks, whose figure you still correct. A limit that compares with the base is never one, since a rule such as "at least 30% below the base" is unmet on the default branch by design. A failed part keeps its `(already true)` mark, because whether the work should make it hold is the person's decision.

  - **Record.** Further Notes gets one block with this opening line, replacing the block an earlier check wrote:

    ```
    Tried <date> on <default branch> at <commit>:

    - <where the part sits>: <enough of its words to identify it>: <result>
    ```

    A part sits at `Verification step <n>`, `Setup` (a condition above the list), `Stop rule`, or `Claim`. Its result is `passed`, `failed`, `corrected`, or `not run: <reason>`. A Stop rule line also gives the measured value, a `corrected` line the old and the new value, and a part run on an existing page, command, or call in place of a new one names which. A Spec with no part to try has no block. A `failed` line stays only in a draft that waits on a question: when the target is a Spec already on its Issue, the body rewrite leaves those lines out and the report alone names the parts.

</validation-checklist>

### 4. Report

Read [`technical-writing/SKILL.md`](../technical-writing/SKILL.md) and follow it — `/technical-writing` does not load as a skill. Then report in under 200 words, at its bar: what you corrected, what's still open as a question, and, for a Spec, how many parts were not run.

List failed checks apart from the questions, under a **Failed checks** heading that appears only when there is one: for each, the part, what was expected, and what you saw. This list does not count toward the 200 words.

Done when every checklist item has been checked against every section it applies to, every finding is corrected in place, listed as an open question, or listed as a failed check — none silently dropped — every part to try has its result, and your copy is removed.
