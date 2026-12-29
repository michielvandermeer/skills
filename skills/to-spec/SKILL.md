---
name: to-spec
description: Turn the current conversation into a Spec and write it onto its Issue in the repo's Tracker — no interview, just synthesis of what you've already discussed.
disable-model-invocation: true
user-invocable: false
---

This skill takes the current conversation context and codebase understanding and produces a spec (you may know this document as a PRD). Synthesize what the conversation already settled: the person has answered those questions, and asking them again spends their time on a decision they made. A decision the conversation did not settle is not yours to close: read [`grilling/SKILL.md`](../grilling/SKILL.md) and ask it as one round in that format — `/grilling` does not load as a skill — then continue.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching. Read the Vision too: [VISION-FORMAT.md](../domain-modeling/VISION-FORMAT.md) says which of its files to read. This skill never writes it. Read the repo's Coding standards, found the way `/code-review` finds them, listing each document's headings and reading the sections that bear on the change. Prescribe only what they allow: a Spec that contradicts one costs its run an Iteration, as mvdmio-suite #540 did when it reworded `Localizations.*` keys in place.

2. Sharpen the task first. Ask how a top expert would approach it: the sources they would read first, the methods they would use, and how they would check from outside that the result is right. Ask what the person is really after, and whether the request is over- or underspecified for that. Drop a constraint you brought in that does not serve that goal as readily as you add one that does, and ask about one a person settled as a `/grilling` question when it works against the goal. Fold in only what makes the change better, not bigger. The sharpening shapes the draft, and only its result reaches the Spec.

Choose the smallest change that does the work, riding what the code already does ([ADR-0065](../../docs/adr/0065-a-spec-takes-the-smallest-change-that-does-the-job.md)). This binds every implementation choice you make yourself. A choice a person settled keeps its width: their answer in a grilling round, a declaration that stood through its round, a line the Issue or brief states outright, or a line of the Vision. A choice you reasoned out earlier in this conversation — during `/triage`, say — is yours, and this rule binds it. Where the Issue proposes several remedies, take the smallest that does the work. A decision that builds a new mechanism where the code already does the same job another way says why that way falls short. A decision that guards against a failure names that failure and how it realistically happens; a failure nobody can describe that way buys no width. Width governs how the change is built; what the person meets follows [Experience first](PRINCIPLES.md#experience-first).

Hold the Spec to the **Planning principles** in [PRINCIPLES.md](PRINCIPLES.md). Where one asks for work this conversation has not done, such as a baseline measured or a premise checked, do it before drafting. Where one needs a person, such as a prototype or a split, draft without it; the Validator reports the gap.

Then sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

3. Pick the Spec's **Issue**: the one the caller names; otherwise the Issue this session started from; otherwise, or when the caller asks for a new one, a new Issue that step 6 files.

Issues live in the repo's **Tracker**: carry out each operation on one — file, read, list, rewrite, set status, comment, link, close — as `.agents/refs/tracker.md` says, or as [setup/LOCAL.md](../setup/LOCAL.md) says when the repo has no ref.

Draft the Spec using the template below in a new temporary file in the OS temp directory. On a local Markdown Tracker the Issue file itself is the draft: file it at this step when the Issue is new, and write step 6's title, body, and blocked-by link into it. The status waits for step 6, so until then an existing Issue keeps its old `Status:` line and a new file has none. Read [`technical-writing/SKILL.md`](../technical-writing/SKILL.md) and follow it first (`/technical-writing` does not load as a skill): a Spec is read cold, weeks later, by someone who was not in this conversation, so it holds the durable-document bar. Problem Statement, Solution, How to Verify It, and User Stories are the **Product reader**'s — someone who knows the product but not its code, such as a QA tester. There, "the user" is the person who uses the part of the product the change touches, and the sections name only what that person meets on the product and terms `CONTEXT.md` defines. Every file, function, class, and internal part goes in Implementation Decisions. In a repo with a `CONTEXT-MAP.md`, every `.agents/<kind>/` path in this skill gains a context subfolder — follow [domain-modeling/CONTEXT-PATHS.md](../domain-modeling/CONTEXT-PATHS.md).

4. Dispatch a fresh **Cold reader** (`skills:cold-reader`, `agents/cold-reader.md` at the plugin root) with the draft's absolute path as the whole prompt. It gets no repo and no conversation. The Cold reader is pinned to Sonnet at medium effort ([ADR-0082](../../docs/adr/0082-a-cold-reader-explains-a-new-spec-back-before-the-validator.md)). A host without that agent type dispatches `general-purpose` with the same prompt.

Wait for it.

The reply is finished when it holds What changes for the person, What gets built, What stays out, and Guesses. Compare it with the settled design you already hold: the confirmed Read-back in `/grill-with-docs`, the triage conversation in `/triage`, the Map's Decisions so far and its resolved tickets in `/wayfinder`, or the verdict in `/prototype`. For each part the retelling misreads and for each Guess, rewrite that part of the draft so it states the settled decision in one reading only. Rewrite once, with no second Cold reader pass and no question to the user about what was settled. A Guess whose answer the settled design does not hold is a decision the conversation did not settle: ask it as the one round the opening paragraph names, then rewrite from the answer.

Hold the **Cold reader** list for step 5, which shows it directly above the Validator's report in the same turn. The list has one line per rewritten part: what the Cold reader read it as, and what it now says. When nothing was rewritten, one line says the Spec read as intended. The list is read by a person and follows [`technical-writing/SKILL.md`](../technical-writing/SKILL.md).

A failure, no reply, or a reply missing a part makes the list one line saying the Cold reader did not finish, and the run goes on to step 5. This differs on purpose from a Validator failure, which ends the session: the retelling only advises.

5. Dispatch a fresh **Validator** (`skills:validator`, `agents/validator.md` at the plugin root) with two absolute paths: the draft, and [validate-spec/SKILL.md](../validate-spec/SKILL.md). Those paths are the whole prompt. The Validator is pinned to Sonnet at medium effort ([ADR-0052](../../docs/adr/0052-a-fresh-validator-checks-a-new-spec.md)). A host without that agent type dispatches `general-purpose` with the same prompt.

Wait for it.

The report is finished when it is the Validator's checklist report: corrections, failed checks, open questions, or a report that names none of them. Show the Cold reader list, then that report, to the user. The report is what you carry forward from the check. A finished report with no failed check continues at step 6. Open questions are shown, not asked, and leave step 6 free to run.

A failed check (something the Spec says is already so, that the Validator found false) holds step 6 ([ADR-0089](../../docs/adr/0089-the-validator-tries-what-a-spec-calls-already-true.md)). Ask one round, in the format the opening paragraph names, with one question per failed check that says what was expected and what the Validator saw, and give the draft's absolute path in the same message. Typical answers: the work fixes it, so the part becomes `(changes)` and an Implementation Decision covers the fix; the check is reworded to what holds today; or it is dropped and named in Out of Scope. While the round is open, step 6 and anything the caller does after `/to-spec` stay unstarted. A session that ends there leaves the draft as its only record, with no further write to the Issue and no commit.

Rewrite the draft from the answers, leaving the Further Notes block that records the tried parts for the next check to replace. Dispatch a fresh Validator with the same two paths and show its report. The Cold reader runs once, and its list is shown once. Repeat from the failed-check round until a finished report names no failed check.

Any other result, from the first Validator or a later one, ends the session before step 6. Show the Cold reader list if the user has not seen it, tell the user the check did not finish, and give the draft's path. The draft stays as the Validator left it. Step 6 stays unstarted, and so does anything the caller does after `/to-spec`.

6. Write the draft the last Validator left to the Spec's Issue in one update: rewrite its body with the draft, set its status to `ready-for-agent` — `ready-for-human` when a person builds it — and, when the caller names an Issue that must land first, link it as blocked by that Issue. A new Issue is filed with a title naming the change and that body, status, and link. On a local Markdown Tracker the draft already holds all of this update but the status: set it now.

Then commit the files this session created or changed — glossary, `VISION.md`, and ADR edits, the prototype folder, and on a local Markdown Tracker the Issue files — staged by name, on the branch you are on, without asking. A commit that writes an ADR names the Issue's reference in its message. Leave every other working-tree change alone; another session may own it. When `/wayfinder` is the caller, leave the commit to `/wayfinder`, which makes one commit for every Spec it cut.

<spec-template>

## Problem Statement

What goes wrong for the user today, told as they meet it on the product.

## Solution

What the product does for the user once this lands: the screens, controls, commands, and messages they meet. When nothing changes for them, as in a refactor, one sentence says so.

## How to Verify It

A numbered list of **Verification steps**, covering every element of the Solution. Each is the setup it needs, the steps a person takes on the running product, and what they then see:

<verification-step-example>
1. Sign in as a customer with two accounts. Open Accounts. You see each account with its balance, and a total at the bottom.
</verification-step-example>

For a library, the person is the developer who calls it: call this, and get that back. When nothing changes for a person, one sentence says so and the list is empty.

## User Stories

A numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

The list is complete when every person the change affects has a story for each thing the Solution says that person meets.

## Implementation Decisions

When the settled design puts the whole change in one other repository, the **Target repository**, the first line under this heading is `Repository: <path>`, relative to the root of the Issue's own repository, such as `Repository: ../billing`. Any other Spec has no such line, one whose change spans both repositories included.

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Hold every decision to step 2's width: the smallest change that does the work, and the reason for any new mechanism or guard.

Name modules and behaviours: a file path or a code snippet goes stale quickly, and a stale one misleads the next reader.

Exception: the `Repository:` line above, and a prototype folder at `.agents/prototypes/<slug>/`, which is named, not inlined. A snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape) may still be inlined within the relevant decision — trim to the decision-rich parts.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Every element, class, attribute, or output a test reads is one the repo's testing documents allow, such as the text or state of the element under test or a hook they list. mvdmio-suite #775 asked tests to read the `button` and `primary` classes and `data-assistant-open`; its run dropped those assertions.
- For a bug, the test that fails on today's code
- The tests to add, each named by the behaviour it proves and the seam it drives, with one line on what it catches and what it misses: one per behaviour no existing test fails on. A rule that reaches several apps or surfaces gets one test over that family, in place of one list of cases per member.
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Stop Rules

One bullet per **Stop rule**, written for a developer new to the repo. Each names what is counted, over what scope (the whole change, or each named part), the threshold, and the figure measured before this Spec, with how it was measured. The threshold takes the form the Fix of [Explain the number](PRINCIPLES.md#explain-the-number) gives, with the run count where results vary. Write only the Stop rules the settled design chose. Leave this section out when there are none.

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
