# Changelog

## 2026-12-30: /vision takes one answer
`/vision` now shows the proposed Vision as one numbered draft per `VISION.md`, about ten entries at most, and you answer with the exceptions, such as "yes, except 3 and 7"; a line gets its own question only when its evidence conflicts or is missing, or when it would change an existing line. Once nothing is open, the run commits without a final read-back. Before, every proposed line was its own question, and a first round could hold 22 questions and almost 2,000 words.

## 2026-12-29: A Vision replaces Grilling profiles
Type `/vision` to write `VISION.md`, which says what a project is for and which principles settle recurring choices, so a grilling session states those answers with the line it used instead of asking, and writes no ADR for them. Grilling profiles, Habits, and `/maintenance-learn-habits` are gone, and your first `/vision` run in a repo offers each old profile's lines as candidates before it deletes the profiles. Before, a session kept asking choices that principles you had long settled already answered, and a Habit only changed which option was recommended.

## 2026-12-18: Grilling compares the Issue's fix
When you grill an Issue that names a fix, round 1 now states the Issue's goal apart from the fix, shows the fix as the Issue's proposal, and later compares it with other ways to reach the goal, as a Question when you might pick another or as one Declaration when the proposal plainly wins. The session also names the belief its plan rests on most and checks it when a cheap check exists, and every bug session searches the Tracker and the git log for earlier failed fixes and questions their shared assumption. Before, the session took the Issue's fix as settled and refined it, so a weak guess written before anyone read the code reached the Spec unchallenged.

## 2026-12-10: Land verifies only on shared files
`/implement` now sends a second Verifier after the rebase at land only when the work that landed meanwhile changes a file the run's own change also changes; otherwise the run lands on its last Verify and the final report names the skipped range. `/code-review` and the run's Review now read the Spec's Testing Decisions as well as its Implementation Decisions, so a Hard violation that either asks for is a Judgement call that names the decision. Before, every rebase over new code cost a Verify of about 15 minutes, and the Review sent the run back for a test rule your Spec had already decided.

## 2026-12-10: Sessions read named files themselves
`/grill-with-docs`, `/brainstorm`, and `/explain` now read a file themselves when they can name it, and send an Explorer only when the read spans many files; a Round that needs a fact a running Explorer was sent for waits for its report. `python benchmark/recount_grilling.py` counts how grilling sessions use Explorers, so the change can be compared with the figures before it. Before, these sessions could read no code and waited minutes on an Explorer for a fact in a file you had already named.

## 2026-12-10: Writing standard asks for goals
`/writing-for-agents` now tells you to give an agent the goal, the reason, and a completion criterion first, and to write ordered steps only where order matters, nothing may be skipped, or a named measurement shows the steps pay. It also asks each rule to say when it applies and why, requires a sub-agent only for a stated reason, and offers a higher effort setting or a stricter completion criterion instead of a stronger word. Before, it pushed steps into every document and offered a louder word for shallow work, and the `/to-spec` template asked for a "LONG", "extremely extensive" list of user stories, which now has a completion criterion.

## 2026-12-07: Stop rules compare with base
A Stop rule's limit now compares your change with the base branch as it stands when the run verifies, and a result that differs between runs counts only when it repeats; a fixed number stays only when something else requires it. The Spec check raises an open question when a limit rests on one measurement or a varying result has no run count of at least two, and a halted run reports the figure on both sides. Before, a number measured while the Spec was written could halt a fine change because other work had moved it or a timing had varied.

## 2026-12-04: Specs can target another repository
When a Spec's whole change belongs in another repository on your machine, `/to-spec` now names it on a `Repository:` line, and `/implement`, started from the Issue's repository as usual, claims the Issue there, then builds, lands, and pushes in the other repository under that repository's rules. The run's last lines say when the Issue stays open, which with the local Tracker is every time, and a Tracker ref set up before this change needs a **Closing reference from another repository** line before the commit can close it. Before, `/implement` had no path for this: it found nothing to commit where it started and halted although the work was finished.

## 2026-12-04: Base-red tests are checked once
When a test already fails on the base branch, a later Verify of the same `/implement` run, resumes included, now reuses the earlier check as long as the failure message is the same and nothing the test reads has changed there, and any doubt still means a fresh check. The final report names the commit checked and the failure message for each such test, and a reused result also names the Verify that checked it. Before, every later Verify built the base branch and ran the test there again, which slowed landing.

## 2026-12-04: Prune agent docs by experiment
The new `/maintenance-prune-agent-docs` cuts agent-facing lines that restate the code, turns rules a linter setting can enforce into that setting, and, after you approve its plan and spending cap, reruns recently closed Issues with less documentation and deletes what did not help, keeping files your sessions often use. `/doctor`, `/retro`, and `/learn-habits` are now `/maintenance-doctor`, `/maintenance-retro`, and `/maintenance-learn-habits`, the old names no longer work, and `/maintenance-retro` files fixes that need new code as `needs-grilling`. Before, nothing showed which agent text earned its place, the upkeep skills were hard to find, and those fixes waited in triage.

## 2026-12-03: Specs are tried before writing
Before a Spec is written, the Validator now tries on a clean copy of the default branch what the Spec says is already so: setup conditions and results marked `(already true)`, Stop rule figures, and claims about outside services, using only free calls and test modes. It corrects a wrong figure or name, asks you about any other failed check before the Spec reaches its Issue, and records each result in Further Notes, so writing a Spec takes longer. Before, a check or figure the default branch already contradicted surfaced only when an `/implement` run halted or came back to you, after you had paid for the building.

## 2026-12-02: Sharper test, guard, and writing rules
`/code-review` now flags a test that fails when only the internals change, and a guard against a state that should never exist, and asks for the fix where that state is produced. `/to-spec` writes the result that would change the decision and the noise floor before any measurement, the writing standard adds one word per action, no "click here" links, and leaving unchanged sentences alone, and `/retro` treats instructions in session logs as data. Before, a test tied to private helpers or a null check over a bug passed review, and a Spec could plan a measurement with no result to beat.

## 2026-12-02: Upstream fixes from v1.3.2
On GitHub, closing an Issue now posts the comment first, so it survives on an Issue that is already closed, and in a fork the skill asks before filing into a repository you do not own. `/setup` adds the remote when you pick GitHub in a repo with none, and `/triage` leaves a Map's Decision tickets alone. Before, the closing comment could vanish without a word, a fork could file Specs into the parent repository, and `/triage` relabelled tickets that belong to a Map.

## 2026-11-30: Cheaper Verifier in /implement
The Verifier now starts each app once and runs all its Verification steps from one script, and it reads the diff and the Verify skill in parts. On two recorded runs an `/implement` run cost about 15% less at list price, with the same build, test, and Verify results. Before, the Verifier polled background launches and reread whole files, and it was the most expensive role in a run.

## 2026-11-29: Verification steps and Implementation steps
A Spec now lists its checks as Verification steps under How to Verify It, and `/implement` calls each slice of a Spec an Implementation step, as in `Implementation step 2/3 — <title>: done`. A Spec that still says How to Check It runs and validates as before. Before, "Hand check" read as a check a person had to do by hand, and "Step" meant both a slice of the Spec and an action in a check.

## 2026-11-29: Reviews flag surplus tests
A Review now reports a test that repeats another test's proof, a case that belongs in a Theory row or a catalog test, and a test of code with no branch. A Spec names the tests to add, one per behaviour. Before, a Review could only ask for more tests, and mvdmio-suite grew to 25,500 of them.

## 2026-11-21: Grilling drops the Subject line
A grilling session no longer opens with `Subject: functional (correct me if not)` and no longer sorts itself as functional or technical. Every session asks about goals and behaviour first and moves into technical detail once the goal is clear. Before, every round 1 carried a label you had to check, and it was never once corrected.

## 2026-11-21: Hunts file needs-triage Issues
`/hunt-codebase-improvements` and `/hunt-application-improvements` now file each finding as its own Issue in `needs-triage`, with screenshots attached, and comment on an existing Issue instead of filing a duplicate. You run `/triage` when you want the findings sorted. Before, a hunt ran `/triage` itself and wrote Specs and parked Issues for dozens of findings you had not read.

## 2026-11-21: Hunt the whole running app
`/simulate-first-users` is now `/hunt-application-improvements`: it starts your app locally through its verify skill and sends ten Hunters through all of it, adding an attacker, a search crawler, a keyboard user, a design reviewer, and a privacy reviewer to the five first users, with findings ranked by severity and an optional stop goal such as `stop after 10 minutes`. `/hunt-codebase-improvements` gains Security, Payments, and Operations axes for leaked keys, unchecked webhooks, and missing backups, and takes the same stop goals. Before, a run walked only toward one first success and saw nothing an attacker, a crawler, or a reviewer would.

## 2026-11-19: Contradictory Specs are caught
`/validate-spec` now pairs each Hand check with the User Story or Testing Decision it proves, checks every general rule against the lists it covers, and measures every count, baseline, limit, or price from its source instead of copying the Issue. Before, a Spec could pass with a Hand check that Testing Decisions ruled out, or a listed item that broke a rule the same Spec stated, and the `/implement` run halted later.

## 2026-11-18: Glossaries stay domain-only
`/doctor` now checks every `CONTEXT.md` and deletes entries that are not domain terms, sections that are not glossary, and text about how the app uses or builds a term. `/domain-modeling` applies the same test before it writes an entry. Before, glossaries kept growing with rules, UI layout terms, class names, and example dialogues.

## 2026-11-18: Grilling questions are less rigid
A `/grill-with-docs` question now comes in plain prose with one recommended answer, which you accept by saying "yes", and gets lettered options only when the answers are a small closed set. A `---` line now separates questions, and round 1 opens with the `Subject:` line instead of an orientation sentence. Before, nearly every question came as an a, b, c list.

## 2026-11-18: Terms come with scenarios
Every `/grill-with-docs` question that defines or names a term now ends its explanation with a table of scenarios where the term would be used, including boundary cases, so you can correct the definition against concrete cases. Before, you judged a proposed term from its wording alone.

## 2026-11-11: Broken Stop rules halt the run
A Spec can now hold a Stop Rules section, and an `/implement` run halts when the finished change breaks one: it lands nothing, quotes the rule and the count it measured, and tells you the Issue needs a new grilling session. To build a corrected Spec, delete the run's branch and worktree, then run `/implement` again. Before, such a run landed and reported the gap only as a deviation.

## 2026-11-08: Resume names a changed Issue
A resumed `/implement` run now tells you in one line when its Issue's body changed after the run started, and how to build the new text: delete the run's branch and worktree, then run `/implement` again. The run carries on with the text it started with and never stops to ask. Before, it sometimes stopped to ask and sometimes said nothing.

## 2026-11-08: Specs are read cold first
Every Spec that `/grill-with-docs`, `/triage`, `/wayfinder`, or `/prototype` writes is now read first by a Cold reader that sees only the draft, retells it, and names each sentence it could read two ways. The session rewrites each misread part to state what you decided and shows you a short **Cold reader** list before the Validator's report. Before, a sentence only you could read correctly went through to `/implement`, which built the other reading.

## 2026-11-08: First users stop using a phone
`/simulate-first-users` no longer sends a First user on a 375px phone screen; the third First user is now the slow-connection user, who uses a desktop screen over slow 3G and is annoyed by anything slow to appear or with no sign it is loading. Before, every run reported phone-width findings for apps that have no phone layouts, and those findings ended as Issues closed as not planned.

## 2026-11-08: Doctor trims Coding standards
`/doctor` now has a Standards health pass that cuts every Coding standards rule to one line of at most 40 words, merges duplicates, drops stale rules, deletes rules a check fully enforces, and moves text that is not a rule into `.agents/refs/`. Its report shows words per file before and after, and `/retro` writes each new rule in the same short shape. Before, standards grew without limit, and an `/implement` run paid for every word of them again on every Step.

## 2026-11-07: Runs stay in their worktree
Every agent an `/implement` or `/hillclimb` run starts is now told the worktree's absolute path and edits files only under it. An Implementer that finds an edit outside it redoes the edit in the worktree, and the run's final message names the stray file to check in your main checkout. Before, a Step's edit could land in the main checkout and be missing from the branch.

## 2026-11-07: Empty Review no longer passes
An `/implement` run now reruns a Review once when its report does not end with the `Standards: <h> hard violations, <j> judgement calls` line, and stops with a message that the Review returned no report if the second one fails too. Running `/implement` again then picks the run up from where it stopped. Before, a Review that returned no report counted as a pass, so findings it never reported went unfixed.

## 2026-11-07: Hillclimb works in Claude Code worktrees
`/hillclimb` now creates the second checkout it measures against before it enters its own worktree. After each kept Attempt it moves that checkout by leaving the worktree, checking out the new commit, and entering the worktree again. Before, it ran git inside the other checkout from within its worktree, which Claude Code refuses, so the first kept Attempt in a worktree session could stop the run.

## 2026-11-07: Hook refusals stop the run
When your repo's commit hook refuses one of an `/implement` run's own bookkeeping commits, such as its Spec copy over a file-size limit, the run now stops, quotes the hook's message, and tells you to exempt `.agents/runs/` in that hook and run `/implement` again. A run never rewrites its Spec copy, so to build a changed Issue you delete the run's branch and worktree and start again. Before, the run carried on with the Spec copy uncommitted and lost it at the next reset.

## 2026-11-04: Resume starts from the findings
When an `/implement` run halts on findings from its third Iteration, running `/implement` again now hands those findings straight to an Implementer, then reviews only the fix and runs Verify in full. Any commit you make after the halt counts as progress, so a finding you fixed by hand needs no second fix. Before, a resume started with a Review of the whole diff and a Verify to find what the halt had already reported, which cost about 13 minutes in one run.

## 2026-11-04: Retro reads many sessions
`/retro` now reads a window of past sessions, the last 100 in the repo unless you name your own, such as `/retro past week`, and it works best in a clean session. It writes a rule or check, or files an Issue, only for a lesson at least three sessions show, and it stops if the window holds fewer than three. Before, it judged one session alone, so one-off fixes became rules, and `/retro <session>` no longer works.

## 2026-11-04: Step files carry your rules
An `/implement` run now copies the Coding standards rules and Design principles that apply to each Step into that Step's file, word for word, so the Implementer has them in front of it before it writes code. Before, the Implementer was only told where your rules live and opened them in about 40% of runs, so many runs went back for another round over a rule it never read.

## 2026-11-03: Retro runs only when you type it
`/implement`, `/triage`, `/grill-with-docs`, `/wayfinder`, `/brainstorm`, `/doctor`, and `/hillclimb` no longer run `/retro` when they finish, so an `/implement` run also makes one push instead of two. Type `/retro` yourself when you want it. Before, it judged one session at a time, which turned one-off fixes into rules and missed context that later sessions supply.

## 2026-11-03: Mark a rule as judgement
Start a rule in your Coding standards with `[judgement]` and breaking it is reported as a Judgement call, so an `/implement` run no longer goes back for another round over it. A rule with no marker, or one that starts with `[hard]`, still counts as a Hard violation, and so does any break that causes a wrong result, a crash, or lost data. Before, every rule you wrote down sent the run back when broken, even ones you meant as advice.

## 2026-11-03: Cheaper re-Verify at land
When another run lands on your base branch while an `/implement` run works, the Verify after the land rebase now builds and runs the whole suite, but runs a Hand check only when the files the base gained are ones its journey reads. Before, that second Verify re-ran every Hand check, browser journeys included, even when the new commits touched no screen, which cost about $100 per two weeks in one repo.

## 2026-11-03: Pre-review check before review
An `/implement` run now runs your repo's Pre-review check, a command named on a `Pre-review check:` line in `AGENTS.md` or `CLAUDE.md`, after every Implementer and before the review, and the Implementer must leave it passing. Before, a rule break a script could have caught went to the review, which sent the whole run back for another round of fixes.

## 2026-11-02: Wayfinder ends on a ticket table
Every `/wayfinder` session now ends with a table of the map's tickets, with each ticket's reference, title, and status: resolved, ruled out, claimed, blocked, or available. Before, a session showed only the ticket it worked, so you had to open the Tracker to see where the whole effort stood and which ticket to run next.

## 2026-10-31: Lone leftovers join Small questions
`/wayfinder` now starts a Small questions ticket for a lone leftover grilling question, and a leftover from a later round joins that ticket while you have not claimed it. Before, a lone leftover got a ticket titled after its question, which left a later leftover nothing to join and cost you a session for each.

## 2026-10-28: Specs follow your testing rules
A Spec's Testing Decisions now name only what your repo's testing documents allow a test to read, and `/validate-spec` rewords any assertion they forbid to the element's text or state. Before, a Spec could ask tests to read a styling class or a `data-*` attribute your testing rules ban, and the `/implement` run dropped those assertions at the cost of an extra Iteration.

## 2026-10-27: Fewer skills in your slash menu
`/grilling`, `/domain-modeling`, `/technical-writing`, `/to-spec`, and `/validate-spec` are now Library skills: `/grill-with-docs`, `/triage`, `/wayfinder`, and the other skills that use them read them from disk, and they are gone from your slash menu and from every session's context. `/resolving-merge-conflicts` now loads on its own when you ask to merge and resolve the conflicts, and `/retro` stays a command you type. Before, five skills nobody typed filled the slash menu, and their descriptions sat in every session for requests that almost never came.

## 2026-10-27: Simulate first users before launch
`/simulate-first-users` sends five simulated first-time users through your app, each in its own Playwright browser: the impatient one, the skeptic, the mobile user on a 375px screen over slow 3G, the non-native English speaker, and the breaker. What tripped them up, ranked by how many hit it, goes through `/triage` into Issues, and `/triage` now attaches the screenshots a report references to the Issue it files, or names the files for you to add when your Tracker ref was copied before this change. Before, nothing walked your app as a newcomer would, and a screenshot in a report never reached its Issue, because the Tracker had no way to attach one.

## 2026-10-22: Review flags weak tests
`/code-review` and the agents of `/implement` now flag four more kinds of weak test in every repo: a test that asserts below the level it acted, such as an HTTP test that checks the database, a tautological test that passes whether or not the code works, a test that depends on a sleep, the clock, or run order, and a new error branch or limit with no test. These findings advise, and the README's new section "Teach the skills your rules" shows how to make a rule binding in your repo. Before, no rule covered a test that checks the database after an HTTP call or an error path left untested, and nothing told you where to write your own rules.

## 2026-10-20: Specs respect your Coding standards
`/to-spec` now reads your repo's Coding standards before it drafts a Spec, and prescribes only what they allow. Before, it read the glossary and ADRs but not the standards, so a Spec could ask for what a rule forbids, such as rewording a localization key in place where the repo requires a new key. Review caught it, and the run spent a second Iteration on the fix.

## 2026-10-19: Retro files structural fixes as Issues
`/retro` now tries to fix a corrected mistake through the code's structure first, then with a check, and writes a rule only as a last resort. A fix that needs new code, such as a shared module, a Roslyn analyzer rule, or a test, becomes a `needs-triage` Issue listing every other copy of the mistake, and a rule guards in the meantime. Before, `/retro` wrote a rule even where code could have made the mistake impossible, left the other copies for the next agent to copy, and kept rules in your Coding standards that a check already enforced.

## 2026-10-18: Implement Steps respect Changelog rules
`/implement` now checks `AGENTS.md`, `CLAUDE.md`, and `.agents/refs/` for who writes the Changelog, and plans no Changelog work into a Step when the repo says the driving session does. Before, a Spec that asked for an entry could put it into a Step, and the Step agent wrote it against the repo's rule, so Review flagged it and the session had to restore an entry the agent had deleted.

## 2026-10-17: Spec decisions stop review loops
`/code-review` now reports a finding that a Spec decision explicitly mandates as a suggestion, even when it breaks a written coding rule, so it no longer sends an `/implement` run back for another round. Before, the review raised it as a rule break whatever the Spec said, the agent declined it because the Spec wins, and the review raised it again, so a run spent an extra round or stopped to ask you.

## 2026-10-17: Specs and retros run again
`/triage`, `/grill-with-docs`, `/wayfinder`, `/prototype`, `/implement`, and the other skills that end in `/to-spec`, `/retro`, or a conflict resolution tell the agent more plainly to read that step's file, so the step runs. Before, the agent often tried to start the step as a skill instead. Claude Code refused, since those skills only start when you type them, and the agent dropped the step: a `/triage` run asked you to type `/to-spec` yourself, and 22 of 24 `/triage` runs on 2026-10-17 skipped their retrospective.

## 2026-10-17: Parallel triage drafts stay apart
`/triage`, `/pr`, and the GitHub Tracker template now put each comment or description draft in its own temporary folder instead of a path built from the Issue number. Before, two `/triage` sessions on one parent Issue overwrote each other's draft, and a failed command posted the other session's stale comment. A repo that copied the GitHub Tracker template earlier keeps its own copy and gets the fix from `/triage` and `/pr` alone.

## 2026-10-17: Reviews respect Spec decisions
`/code-review` now reads the Spec's Implementation Decisions and no longer suggests a change that a decision there already settles, and `/implement` hands it the Spec to read. Before, the review could suggest a shared helper the Spec had ruled out, the next agent added it, and verification then failed the round for contradicting the Spec.

## 2026-10-17: Specs checked for false "no edit" claims
The check that runs on every new Spec now tests claims such as "the README does not mention this, so it needs no edit" by searching the repo and reading its `CLAUDE.md` rules, and it corrects the Spec when the claim is false. Before, such a claim passed unchecked, so an `/implement` run got an instruction its own review and verification then contradicted.

## 2026-10-16: Review opinions no longer loop
`/implement` now sends a change back for another round only when the review finds a broken coding rule or a real defect, such as a crash or a wrong result, or when verification fails. Design suggestions are fixed if another round runs anyway, and otherwise listed in the final report. Before, every review comment started a full extra round, so a small fix could take three rounds and cost half again as much as before the loop.

## 2026-10-16: Agents work in the run worktree
`/implement` and `/hillclimb` agents now work in the run's worktree even when the session itself could not move into it, as happens on Windows. Before, they could start in your main checkout, so the verifier checked the base branch instead of the change and passed it unseen.

## 2026-10-16: Choose agent models per repo
Run `/setup models` to pick the model and effort each of the plugin's sub-agents runs at in your repo, such as running the explorer on Sonnet instead of Haiku. The choices are saved in `.agents/refs/models.md` in the repo, not in your global Claude settings, and the first `/setup` creates that file with the current defaults. Skills you type keep the models they always used.

## 2026-10-16: Implement plans steps again
`/implement` again starts by slicing the Spec into steps that each fit one agent, then builds them in order before it reviews and verifies the whole change. A small Spec is one step, so the extra cost is one short planning agent, about five percent of a run. A large Spec no longer has to fit in one agent's context, and its landing commit lists the steps.

## 2026-10-16: Setup verify replaces the Run recipe
Run `/setup verify` to give your repo a verify skill that launches the app, drives each feature the way a user would, and keeps the evidence, proven with one full run before it is committed. Run it again later and it checks every feature against the code and the running app and fixes what drifted. `/implement` now checks a change on the running app through that skill, and a repo without one gets those checks skipped with a hint to run `/setup verify`.

## 2026-10-16: Why, and walkthroughs in explain
Ask why some code works the way it does and `/why` traces the reason through git history, pull requests, Issues, and any connected tools, citing each claim and saying how well it is supported. `/triage` and `/grilling` run it before changing code that looks deliberate. `/explain` can now answer as a written walkthrough of how part of the code works.

## 2026-10-16: What did I get done
Type `/what-did-i-get-done` with a period, such as `yesterday` or `last week`, for a short status update of your work in the repo. It reads your commits, the pull requests you opened, merged, or reviewed, and the Issues you filed, closed, or moved, and names any source it could not read.

## 2026-10-16: Specs start from a sharpened task
Before it writes a Spec, `/to-spec` now asks how an expert would approach the task, what you are really after, and which constraints serve that, an idea taken from pstack's `/sharpen`. Every Spec now needs at least one check whose answer comes from outside the change, such as expected values worked out by hand, and the Validator reports a Spec that has none.

## 2026-10-16: Technical writing replaces plain language
`/technical-writing` replaces `/plain-language` as the standard for everything a skill writes for a person, with sentence rules and a catalogue of AI-sounding phrases to cut, both adapted from pstack. Text you read from the skills no longer carries em dashes or semicolons, and a colon only introduces a list or an example. A free-form document such as a README now takes one type: tutorial, how-to, reference, or explanation.

## 2026-10-16: Eleven unused skills removed
`/grill-me`, `/refine`, `/improve-data-structures`, `/codebase-audit`, `/review-spec`, `/handoff`, `/wizard`, `/implement-yolo`, `/diagnosing-bugs`, `/codebase-design` and `/improve-codebase-architecture` are gone; use `/grilling` or `/grill-with-docs` in place of `/grill-me` and `/refine`, and `/implement` in place of `/implement-yolo`. `/to-spec`, `/validate-spec`, `/retro` and `/resolving-merge-conflicts` now run only when you type them or when another skill such as `/triage` or `/implement` reaches its step. Before, the agent could start any of them on its own from a plain request.

## 2026-10-16: Specs follow nine planning principles
Every Spec from `/triage`, `/grill-with-docs`, `/wayfinder` or `/to-spec` is now checked against nine planning principles. For example: leave the implementer nothing to ask, fit one `/implement` run, measure any number the Spec relies on, and name the test that fails today. `/grilling` recommends options by the same list, and `/triage` now looks for earlier failed fixes, measures a number a report claims, and puts its reproduction in the Spec as the first test.

## 2026-10-16: Implement runs as one loop
`/implement` and `/implement-yolo` now run one loop over the whole Spec. An implementer builds it, a review checks it against your coding standards and a set of design principles, and a verifier checks it against the Spec, the full test suite and its Hand checks; a finding from either sends it back, up to three times. Before, a Planner sliced the Spec into steps that each had their own checker, review findings were fixed once with nobody checking the fixes, and `/implement-oneshot`, Safety facts, Proofs and the data-structures pass were separate pieces that are now gone.

## 2026-10-14: Goals can start implement runs
A `/goal` session can now start `/implement`, `/implement-oneshot`, and `/implement-yolo` when its goal names one. Before, these commands ran only when you typed them, so a goal that asked for one could never run it. A plain request to build something still does not start a run.

## 2026-10-13: Learn-habits runs only when typed
Grilling sessions no longer run `/learn-habits` when they end, so your profile no longer changes without you asking. Before, `/grill-me`, `/grill-with-docs`, `/refine`, and `/wayfinder` each updated it on their own. Type `/learn-habits` to rebuild your profile from your past grilling sessions.

## 2026-10-13: Implement no longer writes a Changelog
`/implement`, `/implement-oneshot`, and `/implement-yolo` no longer add entries to `CHANGELOG.md`, and `/document-changes` is gone. Whether a repo keeps a Changelog, and who writes its entries, is now that repo's choice, set in its own `AGENTS.md`, `CLAUDE.md`, or the docs they link. Before, every run wrote one, even in a repo that did not want it.

## 2026-10-12: Specs choose the smallest working change
When `/to-spec` writes a Spec, it now picks the smallest change that does the job and reuses what the code already does. If a Spec builds something new or adds a safeguard anyway, it must say why the existing way falls short or which realistic failure it prevents, and the check that follows flags it when it does not. Before, one Spec after `/triage` moved a security check into a single SQL statement in a shared library, when five lines in the handler did the same job.

## 2026-10-12: Specs open with a part QA can read, and say how to check the change
A Spec's Problem Statement, Solution, and User Stories are now written for someone who knows the product but not its code, such as a QA tester. They name only the screens, controls, commands, and messages a person meets, and leave files and internal parts to the technical sections below. A new How to Check It section after the Solution lists steps a person can follow on the running product, with what they should see. At the end of an `/implement`, `/implement-oneshot`, or `/implement-yolo` run, the agent that re-checks the landing code runs those steps too, and a failed one gets fixed before the run lands. Before, the opening sections often named internal parts and terms defined nowhere, and QA could not tell what had changed or what to test.

## 2026-10-11: Grilling checks a page's markup before changing what it allows
When a `/grilling` or `/grill-with-docs` session is about to declare something that removes, adds, or restricts a field, control, or action on a page, the explorer it sends now reads that page's markup, not only the code behind it. Before, an explorer that reported just "stores the cover string as given" let one session nearly drop the Edit page's free "Cover image URL" field; only a third explorer caught it.

## 2026-10-11: Proofs no longer fail after implement rebases
When a Proof in `/implement` or `/implement-oneshot` checks what the run changed, it now finds the starting point with `git merge-base HEAD <branch>` instead of a commit hash noted at the start. Before, if another session landed work in the same file during the run, the rebase made that work look like the run's own change. The Proof then failed, which cost a Proof fixer and a second Prover pass in one run on 11 October.

## 2026-10-11: Skills pick cheaper models themselves
The skills you type and their helper agents now choose their own model and effort instead of inheriting yours. `/triage` and the `/implement` commands run on Sonnet at high effort, the interview skills such as `/grill-with-docs` run on Opus at high, code reviews run on Opus, and code searches run on Haiku. Before, every run took your session's setting, and three implement, three triage, and one grilling session in parallel used about 16% of a weekly limit in five hours.

## 2026-10-11: Implement lands sooner when other sessions land only notes
`/implement` and `/implement-oneshot` no longer repeat their final proof check when another session lands only notes on your branch during the run's last steps, such as docs or files under `.agents/`. If none of those files is read by a build, a test, or a proof, the check that already passed still counts, and the run lands. Before, each such landing started a new check of 2 to 5 minutes, and other sessions could land again during it. On 11 October one run spent about 5 minutes checking code again that had not changed.

## 2026-10-10: Each implement step reports once
In `/implement`, `/implement-oneshot`, and `/implement-yolo`, the agent that checks each step now waits for its two code reviews to come back instead of setting a timer. Before, a timer still running after the check was done woke the agent, so it reported a second time. The run then waited up to four minutes for that report before it started the next step.

## 2026-10-10: Fewer blocked commands in hillclimb runs
`/hillclimb` now keeps its measurement output in a `scratch/` folder beside its log, inside the run's own working folder, instead of in your repo's `.git` folder. It and its helper agents also run each command as a simple command from that folder. Claude Code blocks a session in a worktree from writing outside it, or from running a command it cannot tell stays inside, as `/implement` runs found on 9 and 10 October.

## 2026-10-10: One grilling profile across your git emails
If you commit under a different git email on each machine, all of them now lead to the same grilling profile. The profile's `Email:` line lists every email you use. When it does not list the one on this machine yet, the profile named after your git name is taken as yours, and the email is added to it when your next grilling session ends. Before, grilling on another machine treated your own profile as a teammate's, so your habits never moved its recommendations.

## 2026-10-10: Implement no longer undoes work that lands during its final checks
`/implement` and `/implement-oneshot` now notice when another session lands work on your branch while the run is doing its final tests and proof checks. In that case the run updates its branch again, tests again, and then lands. Before, the run's single commit could quietly undo the other session's work. On 10 October one run almost removed another run's fix this way.

## 2026-10-10: Fewer blocked commands in implement runs
`/implement`, `/implement-oneshot`, and `/implement-yolo` now run each command as a simple command from the run's working folder, and write files with the agent's file tools. Claude Code blocks a command in a worktree when it cannot tell that the command stays inside, for example one that starts with `cd` or uses a variable. On 9 and 10 October that blocked about 70 commands across nine runs, and each one cost the agent an extra try.

## 2026-10-10: Implement saves its proofs in its own working folder
`/implement`, `/implement-oneshot`, and `/implement-yolo` now save each step's proof files in `.agents/proof/` inside the run's own working folder, not in your repo's `.git` folder. Claude Code blocks a session in a worktree from writing outside that worktree. Because of this, steps often could not save their proofs and wrote the results into the step file instead. The new proof folder carries its own git ignore rule. Your repo's ignore files stay as they are, and no proof file ends up in a commit.

## 2026-10-10: Re-sending implement no longer resets work
If you send `/implement`, `/implement-oneshot`, or `/implement-yolo` again while that same run is still working in the same session, it now says the run is still going and keeps waiting. Before, it could reset the run's working folder and delete what its helper agents had not saved yet, such as the plan being written. A run that stopped, or one you pick up in a new session, still resumes where it left off.

## 2026-10-09: Grilling learns how you choose
Grilling sessions now learn your habits, such as widening a change or leaving out safeguards nobody needs yet, and recommend the option you would likely pick, with a line saying which habit moved it. Each person gets a profile per repo under `.agents/refs/profiles/`, so the round also names which option each teammate would likely pick. The profile updates when a grilling session ends, and the new `/learn-habits` command rebuilds yours from your last 100 grilling sessions in the repo.

## 2026-10-08: Implement lands as one commit
`/implement`, `/implement-oneshot`, and `/implement-yolo` now put one commit on your branch per run, named after the change and ending with the Issue's reference, in place of 7 to 18 commits named for the run's own bookkeeping. The run then pushes right away, so your CI run carries the change's name, and pushes again only if its retrospective changed a file. The step-by-step commits still exist while the run works, so a stopped run can pick up where it left off.

## 2026-10-08: Hillclimb a number toward a target
The new `/hillclimb` command improves one measured number, such as how long your test suite takes, by trying one change at a time and keeping only the changes that measurably help. It records every attempt in your repo under `.agents/hillclimbs/`, so the next effort skips ideas already proven not to help, and it lands the result on your branch the way `/implement` does. The agent also starts it on its own when you ask for something to be made faster, smaller, or cheaper.

## 2026-10-08: Implement skips the re-test after a docs-only update
When your main branch gains commits while `/implement` or `/implement-oneshot` is running, the run rebuilds and re-runs its tests before it lands. It now skips that when the new commits only change documents that no build or test reads, such as another run's notes or Markdown docs, and its final report says which commits it compared and why it skipped. A new commit that touches code, project files, test data or config, or one the run is unsure about, still gets the full re-test.

## 2026-10-08: Proofs run only the tests they need
In `/implement`, `/implement-oneshot`, and `/implement-yolo`, each step's proof now names the narrowest check that shows the step is safe, such as a single test, instead of the whole test suite. The final proof pass no longer re-runs the whole suite, which could add a quarter of an hour to a run. The full test run still happens once per step, as before.

## 2026-10-07: Checker finishes with a new commit
The Checker that finishes each `/implement` Step now lands its fixes and the `done` status flip in a **new commit**. Before, it amended the Step agent's commit, and auto mode could refuse that amend â€” leaving the Step stuck at `built`.

## 2026-10-07: Pull request descriptions show evidence
When the agent writes a pull request description, it now follows one shape: a small picture of the change, before-and-after output showing it works, and how risky it is to merge. A screenshot of a visual change is uploaded with `gh` and never committed to your repo. `/implement`, `/implement-oneshot`, and `/implement-yolo` now also say for each step how hard it would be to undo, and the final report lists that next to each step's proof.

## 2026-10-07: Each ADR gets its own number
Skills that write an ADR now pick its number from your git history across every fetched branch, and check it again just before committing, so two sessions working at once no longer give two ADRs the same number. A deleted ADR's number is no longer handed out again. `/doctor` now finds ADRs in one folder that share a number, gives the newer one the next number, and fixes every link to it.

## 2026-10-06: Implement runs push your branch
`/implement`, `/implement-oneshot`, and `/implement-yolo` now push your branch once the run has finished, so an Issue the work closes, such as one named in `Closes #42`, closes without you pushing by hand. If someone else pushed to the branch first, the run tells you and leaves the work on your machine for you to pull and push. To keep runs from pushing, for example because a push to your main branch deploys, add a line to your repo's `AGENTS.md` or `CLAUDE.md` saying implement runs do not push.

## 2026-10-06: Implement tests each step once
`/implement`, `/implement-oneshot`, and `/implement-yolo` now run each step's full set of tests once instead of twice. The agent that builds a step runs only the tests closest to its change, and the agent that checks the step runs the full set after its fixes, so a second agent still sees every test pass. Runs on Claude Code should finish roughly a tenth faster, and an agent now waits for a long test run to finish instead of starting it again.

## 2026-10-06: Implement re-proves the code that lands
`/implement`, `/implement-oneshot`, and `/implement-yolo` now prove each step one more time at the end of a run, on the code that actually lands, after the final fixes and the rebase have changed it. If a proof fails there, a fixer repairs the code or the proof, or reports that a later step changed that behaviour on purpose, and a second failure stops the run. Runs take slightly longer, and the final report no longer warns that the proofs predate the rebase.

## 2026-10-05: Implement claims its Issue
`/implement`, `/implement-oneshot`, and `/implement-yolo` now claim the Issue they build before they start, so two runs do not build the same Issue. On GitHub and Jira, claiming assigns the Issue to you. If the Issue is already assigned to someone else, the run stops and tells you who has it. The Issue stays assigned to you after the run stops or finishes, so you can pick it up again. Before, the implement commands never wrote to your tracker at all. If you set up your tracker before today, copy the new Claim line from the plugin's GitHub or Jira template into the Issues section of your `.agents/refs/tracker.md`. Without that line, runs do not claim anything.

## 2026-10-04: Explain with pictures
The new `/explain` command explains anything with a picture instead of a wall of text: a diagram in the chat, a web page, or a short narrated video. It picks the format that fits and checks with you first, unless you name the format yourself. Videos use xAI's voice when you have an xAI key, and otherwise a free voice that runs on your own machine.

## 2026-10-04: Bug diagnosis hides secrets
`/diagnosing-bugs` now replaces API keys, tokens, passwords and other secrets with `<REDACTED>` in every command, output and log it shows you. It builds its test loops on environment variables, so a credential stays out of the files it writes. When it finds that the bug came from how the code is structured, it now tells you to run `/improve-codebase-architecture`. Before, it tried to start that command itself, which a skill cannot do.

## 2026-10-04: Domain modeling loads when you edit the glossary
The `domain-modeling` skill now loads when you talk about your project's terms, or when you write or edit a `CONTEXT.md` or an ADR directly. Before, it loaded mainly when you asked to pin down terms or record a decision.

## 2026-10-04: Retro looks for checks you already have
Before suggesting a new automated check, `/retro` now reads your repo's existing lint and check commands and its CI workflow. If a check that would have caught the mistake already exists but is not running, or is broken, it says so instead of suggesting a new one.

## 2026-10-04: Implement picks up a leftover branch
`/implement` now carries on from an earlier run's branch when that run stopped and its worktree was removed. Before, it started the run again and could throw away the work already on that branch. `/implement-oneshot` already worked this way.

## 2026-10-04: Yolo works on a same-named branch
`/implement-yolo` no longer stops when the branch you have checked out has the same name as the Issue. Before, it wrongly said another run was already in progress somewhere else. It still stops when another run really is in progress in another worktree or on another branch.

## 2026-10-04: Wayfinder retro after writing Specs
The `/wayfinder` session that writes a map's Specs now ends with a retrospective, like every other `/wayfinder` session. Before, only that session skipped it.

## 2026-10-04: Map tickets sorted by app
In a repo with a `CONTEXT-MAP.md` that keeps its Issues as local files, a map's decision tickets now sit in the same app folder as the map, such as `.agents/issues/billing/<map>/`. Before, the instructions put them in a folder outside every app.

## 2026-10-04: Work lives in your own tracker
The skills can now keep your work in GitHub Issues, Jira, or another tracker, not only as files in your repo: run the new `/setup` to choose, and it can move your existing work across. Ideas, reports, and Specs are now one Issue whose status says where it stands, so writing a Spec updates that Issue rather than replacing one file with another. When an implement run finishes, its commit closes the Issue once you push, where your tracker supports that; otherwise the final report tells you which Issue to close.

## 2026-10-02: Documents sorted by app
In a repo with a `CONTEXT-MAP.md`, the skills now keep Specs, Ideas, Issues, Prototypes and reports in a folder per app, such as `.agents/specs/billing/`. Work that spans apps, or touches no app, goes in `common/`. `/doctor` moves existing documents into these folders instead of pulling them back to one shared folder, and repos without a map are unchanged.

## 2026-10-01: Proof files are deleted after a run
`/implement`, `/implement-oneshot`, and `/implement-yolo` now delete the folder of proof files when a run finishes. Before, every run left its scripts and screenshots in your repo's `.git` folder, where they piled up. If a run stops partway, the folder stays so the run can carry on later. The final report still lists what each step proved.

## 2026-10-01: Implement lands on your current branch
`/implement` and `/implement-oneshot` now start from the branch you have checked out, compare test results against it, and merge the finished work back onto it. Before, they always used `master`, so a run you started on a feature branch ended up on `master`. If no branch is checked out, the run stops and says so. `/implement-yolo` already stayed on your branch and still does.

## 2026-10-01: Each step proves it works
`/implement`, `/implement-oneshot`, and `/implement-yolo` now finish a step only when a fresh agent has re-run evidence that the risky part of the change works. That evidence must go beyond passing tests, and for a web page, command-line tool, or HTTP service it comes from running your app, using a run recipe the first run saves in your repo. `/implement-oneshot` and `/implement-yolo` now check their work the same way `/implement` does, and the final report lists what each step proved and where the evidence is kept.

## 2026-09-26: Implement checks each step afresh
`/implement` now sends a fresh agent to check each Step once it is built: it runs the browser pass, reviews the Step's commit, and fixes what it finds, so the agent that built the Step no longer does this at the end of a long session. The final review of `/implement`, `/implement-oneshot`, and `/implement-yolo` now sends one fixer for the Spec findings and then one for the Standards findings, each starting fresh, and the `/implement-oneshot` and `/implement-yolo` agent no longer reviews its own work first. Each Step also reads only the results of the Steps it depends on, so runs build the same thing as before but use less of your usage limits.

## 2026-09-26: Implement runs use fewer tokens
The agents that build your code for `/implement`, `/implement-oneshot`, and `/implement-yolo` now read it in fewer, larger pieces. They search for the place first, read a short file whole, and read several files at the same time when they can. They see the same code as before, so what they build does not change, but a run uses less of your usage limits.

## 2026-09-26: Brainstorm explores very different options
New `/brainstorm` takes a vague problem in plain words, or an Idea that is still too loose to grill, and explores it from four very different angles. One angle always searches the web for how other people already solve it, so it names real, current tools. You get a short card per option and its own pick, can go deeper or combine options until you choose, and each option you keep is saved as its own Idea, ready for `/grill-with-docs` or `/refine`.

## 2026-09-25: Doctor fixes ADRs the code outgrew
`/doctor` now checks every ADR against your code. When a migration, a commit, or a newer spec or ADR shows the decision changed on purpose, it rewrites the ADR to say what the code does, or deletes it when nothing of the decision is left. When nothing shows the change was chosen, it leaves the ADR as it is and lists the mismatch in its report as a bug to take to `/triage`, with the evidence it found.

## 2026-09-25: Doctor ends with a retrospective
After `/doctor` posts its report, it now runs `/retro`, as `/implement`, `/triage`, `/codebase-audit`, and the other skills you type already do. `/retro` applies its high-priority suggestions for your agent setup in a second commit after `/doctor`'s own, and lists the rest in its summary. It runs on every `/doctor` run, even when there was nothing to tidy.

## 2026-09-25: Doctor also moves your documents
`/migrate-doc-layout` is gone, and `/doctor` now does its job without asking first: before it checks specs, ideas, and ADRs, it moves every document it can recognise into its place under `.agents/` or `docs/adr/`. Old refinements become ideas, and issues and maps move into `.agents/issues/`. The moves go in `/doctor`'s one commit with every link to the old paths fixed, and the report lists any document it left where it was and why.

## 2026-09-25: ADRs show today's decision
When a decision changes, the skills now rewrite its ADR in place instead of adding a new one on top, and delete the ADR of a decision dropped with nothing in its place. `/cleanup-specs` is now `/doctor`: it still removes finished specs and ideas, and it also merges ADRs that record one decision into one, rewrites ADRs that tell history, and fixes every link to them. It makes all its changes in one commit and then tells you what it merged, rewrote, deleted, and found the code contradicting.

## 2026-09-25: Wayfinder no longer repeats research
When `/wayfinder` starts research on a ticket, it now marks that ticket as claimed before the research begins. If you run `/wayfinder` on the same map while that research is still running, it skips those tickets and works another open one. When only research is left, it tells you research is still running and stops, instead of paying for the same research twice.

## 2026-09-25: Retro learns from fixed mistakes
`/retro` now also reads the code your session changed, including work not yet committed. When the session fixed code that an earlier session got wrong, and the fix holds a lesson future code could repeat, `/retro` adds a rule for it to your repo's coding standards without asking. The agents that write and review code already read those standards, so later sessions avoid the same mistake.

## 2026-09-25: Coding agents check your standards
The agents that write code for `/implement`, `/implement-oneshot`, and `/implement-yolo` now treat your repo's coding standards as rules for every line they write, comments and tests included. Before handing back, each one runs `/code-review` on its own work and fixes what it finds. The agents that fix review findings afterwards also get your coding standards.

## 2026-09-25: Finished specs no longer leave stale waits
When `/implement`, `/implement-oneshot`, `/implement-yolo`, or `/cleanup-specs` removes a finished spec, it now also removes the line in any other spec that said it was waiting on that one. Specs no longer point at a spec that is already gone.

## 2026-09-24: Coding agents use your model
The agents that write code for `/implement`, `/implement-oneshot`, and `/implement-yolo` no longer switch to Sonnet. They now run on the same model as your session, at a lower effort level. This keeps the cost down while your chosen model writes the code.

## 2026-09-24: Wayfinder writes specs in a fresh session
When you finish the last ticket on a `/wayfinder` map, that session no longer writes the specs. It tells you to run `/wayfinder` on the map once more in a fresh session, and that session reads every finished ticket and writes the specs. If you run `/wayfinder` when every open ticket is already being worked on or waiting on another, it tells you which ones and stops.

## 2026-09-24: Wayfinder can end in several specs
When a `/wayfinder` map has no tickets left, it can now split the work into several specs, each one a change worth shipping on its own. It shows you the split first and writes the specs only after you agree, then removes the finished map. A spec that needs another to land first says so, and `/implement` waits until that other spec has landed.

## 2026-09-23: Flaky tests no longer stop runs
When `/implement` or `/implement-oneshot` finishes, it runs the tests again on the latest `master`. If a project fails there, the run now tests that project once more before it tries to fix anything. A test that passes the second time is named as flaky in the final report, and the run still finishes.

## 2026-09-23: Implement runs steps in order again
When you type `/implement`, steps run one at a time, in order, in the run's single copy of the project. Steps no longer get their own copies, so you will not see extra step worktrees or step branches. A run may take a little longer when steps could have run side by side.

## 2026-09-19: Type wizard for setup
Type `/wizard` when you need to provision a service, save credentials, walk a dashboard, or run a one-off migration. The agent can also start it when it hits a step only you can do. It writes a bash script that you run yourself; the script opens each page, captures what you paste, and writes it to `.env` or GitHub secrets.

## 2026-09-17: Planner writes Step files
When you type `/implement`, the Planner is now an agent that can write the Step files, so the first pass leaves those files on disk and the run starts building. A host that has not loaded that agent still uses one that can write files. The run still stops if that pass writes no files or replies with a long note instead of the step list.

## 2026-09-17: Finished steps drop leftover branches
When you type `/implement`, each finished step's branch is deleted once that step is on the run. You will not see leftover step branches in the repository after that.

## 2026-09-17: Implement on this checkout
Type `/implement-yolo` to build a spec in this checkout, on the branch you are already on. It does not open a second copy of the project and does not merge onto master. Review, the Changelog, and `/retro` still run.

## 2026-09-17: Failed land keeps the worktree
When `/implement` cannot merge the run onto the default branch, it leaves the run's worktree and branch in place. The session rebases there and tries the merge again. `/implement-oneshot` does the same.

## 2026-09-17: Step agents read your standards
When you type `/implement`, each Step agent reads the documents that say how this repo wants code written, before it writes tests or code. `/implement-oneshot` does the same. A repo with no such document is unchanged.

## 2026-09-16: No-change grilling writes no Spec
When you confirm a `/grill-with-docs` Read-back (the settled design restated) that we will not do the work, the session writes no Spec. It deletes the Issue or Idea it started from, says it wrote no Spec because nothing will be built, and still runs `/retro`. A Read-back that still names a change still writes a Spec.

## 2026-09-16: Specs carry only ready-for-agent
`/validate-spec` now accepts only `Status: ready-for-agent` on a Spec. It rewrites a leftover `needs-triage`, `needs-info`, or `ready-for-human` line to that value. A `wontfix` Status is a question rather than work to build.

## 2026-09-16: Retro writes this repo only
`/retro` now changes only files in the repository you have open. A suggestion for a skill, a user-wide file, or anything else outside that tree stays in the list so you can do it yourself. The important ones are marked and listed first.

## 2026-09-16: Refine finishes with a Spec
Type `/refine` with an Idea or a Jira ticket. The session asks you what the change should do, offers a prototype, writes a Spec, and puts a short summary back on that Idea or ticket. It finishes in one sitting, and the records that remain are the Spec and the updated Idea or ticket.

## 2026-09-15: Retro runs after session skills
`/implement` and the other session skills now finish by updating the files and tools that steer later runs, then listing what they did. You can still type `/retro`. The important changes land without a confirm step.

## 2026-09-14: Planner stops at the footprint
When you type `/implement`, the Planner stops as soon as it can name the files each Step will touch, writes those files, and starts building. A plan that writes no files, or replies with a long note instead of the step list, stops the run so you can type `/implement` again. It does not send a second agent to invent the files.

## 2026-09-14: Review a spec before building
Type `/review-spec` on the model you want as a second opinion. It proposes edits to the spec, writes the ones you pick by number, and then checks the file still holds together.

## 2026-09-13: Architecture review writes several files
When the architecture report is ready, you choose which suggestions become Ideas and which become Specs. Only a change that is ready to build becomes a Spec. The session then stops so you can grill or implement those files yourself.

## 2026-09-13: Implement runs independent steps together
When you type `/implement`, steps that do not wait on each other now run at the same time, each in its own copy of the project. They join one branch as they finish, so the history stays a straight line. A step that needs another still waits.

## 2026-09-13: Type retro after a session
Type `/retro` to get suggestions for the files and tools that steer later agent runs. Skills do not start this on their own. You apply a suggestion later if you want.

## 2026-09-13: A skill for merge conflicts
When a merge or rebase stops on a conflict, `/resolving-merge-conflicts` works through each hunk, keeps both sides' intent where it can, and finishes the operation. `/implement` uses it when folding steps together or landing the branch.

## 2026-09-09: Oneshot implement without planning
Type `/implement-oneshot` to build a spec in one agent session, without a plan of steps first. `/implement` still slices work into steps. Both still review, improve data structures, and land.

## 2026-09-09: Triage splits and parks
When you run `/triage` on an email, a file, or a ticket, each separate problem becomes its own Spec or issue. Unclear work is saved as an issue that still needs information, a person, or a later grilling session. Work you will not do is not kept as a file.

## 2026-09-07: Grilling waits for its facts
A `/grill-with-docs` session pulls first, sends background readers for every fact it needs from the code, and waits for their reports before asking the questions that depend on them. Facts only you hold are asked as questions.

## 2026-09-07: Grilling ends with a read-back
When nothing is left to ask, the session restates the settled design once, surface by surface, and asks you to confirm before it writes the spec. Glossary entries land as terms settle, ADRs are declarations you can decline, and a screen question goes to `/prototype` instead of lettered options.

## 2026-09-07: Implement runs never push or publish
An `/implement` run never pushes, publishes, or changes a live system; a Step that needs that stops the run and says so. Work in a second repository stays on an unpushed branch named in the final report.

## 2026-09-07: Implement measures green against master
A test that already fails on master is reported, not fixed, and does not block landing. When master moved during the run, `/implement` re-runs the affected projects before landing.

## 2026-09-07: Implement plans survive a retry
The Planner commits the Step files before the first Step runs, so a retry or resume cannot delete them. The Driving session hands paths and reads no Step or Spec itself. It also works on hosts whose shell forgets its directory, and in repos whose default branch is `main`.

## 2026-08-28: Implement agents decide themselves
When `/implement` hits something the Spec or a Step did not settle, the agent working on it decides and keeps going. You still see a Deviation when the choice contradicts the Spec or changes a later Step.

## 2026-08-25: Refine close is simpler
A `/refine` session overwrites the Jira ticket or markdown file it started from after you confirm the text, and no longer asks whether to replace, comment, or skip. It keeps the prototype in the refinement folder next to the briefing, and no longer writes an HTML report.

## 2026-08-25: No suggestions after a session
Skills no longer suggest environment changes when they finish, and you can no longer type `/retrospective`. A session ends when its own work is done.

## 2026-08-24: Retrospective after more skills
`/grill-with-docs`, `/triage`, `wayfinder`, `refine`, `/codebase-audit`, and `improve-codebase-architecture` now finish by suggesting environment changes, the same as `/implement`. The skill you typed runs it. A session still waiting for you does not.

## 2026-08-24: Retrospective after every implement
`/implement` finishes by suggesting changes to the files and tools that steer later agent runs, so the next session is cheaper or more reliable. You can also type `/retrospective` yourself. Suggestions appear in the chat; you apply them later if you want.

## 2026-08-21: Fewer tiny grilling tickets
`/wayfinder` puts leftover one-question grilling work in one Small questions ticket, so you start the skill less often. A tree of related questions still gets its own ticket. You still finish one ticket per session.

## 2026-08-21: Refine scopes through a prototype
`/refine` now settles what is in a project and what is not. After a short grilling it builds a prototype the room can steer, then writes a briefing a developer takes into `/grill-with-docs`.

## 2026-08-15: Prototypes stay for Specs
After you give a verdict, `/prototype` keeps the demo at `.agents/prototypes/<slug>/` and the Spec points at that folder. The worktree and its branch still go, so your working copy stays clean.

## 2026-08-14: Audit a whole codebase
You can now ask for a read-only check of a whole app that looks for simpler data structures and clearer ownership. It writes a report and does not change your code.

## 2026-08-11: Prototype sessions end in a Spec
`/prototype` now builds in a worktree of its own, so your working copy stays clean while you try the demo out. Once you give your verdict, the session writes a Spec naming the question the prototype answered and what you settled, then removes the worktree and deletes its branch. The prototype itself does not survive, so the Spec is the record, and `/implement` builds the real code from it.

## 2026-08-07: Triage ends as Spec
When `/triage` finishes work you can build, it writes a Spec and removes the issue file. Clear issues skip the interview; unclear ones use `/grill-with-docs` first. Open issues still use needs-info, ready-for-human, and wontfix â€” agent-ready briefs on issues are gone.

## 2026-08-05: Changelog of product changes
`/document-changes` writes a Changelog beside each CONTEXT.md â€” one plain entry per shipped product change, newest first. `/implement` runs it before land, so each run that changes a context leaves a record a product user can read.

## 2026-08-05: Upstream upgrades for four skills
Architecture scans drop work that is not needed yet, and logic prototypes produce shareable HTML as the main artifact. Wayfinder treats each unit as a decision ticket and can burn down research in parallel. Writing guidance now covers any document an agent reads, not only skills.

## 2026-08-05: Refine stays functional only
User-facing refine surfaces â€” rounds, HTML, the Complete document, and the Jira write-back â€” describe behaviour only and no longer carry a Technical details section. Domain modeling still updates CONTEXT.md during refine and no longer offers ADRs from that path.

## 2026-08-04: Easier-to-read grilling rounds
Each question opens with a short explainer, uses a Q prefix, and letters closed choices with costs on the option lines. Round 1 starts with a plain orientation so a cold tab still makes sense, and each declaration sits on its own line.

## 2026-08-03: Smaller wayfinder maps
A wayfinder map charts only forks in the road, not every piece of road between them, and aims at the smallest change that does the work. Every map ends in a Spec ready for `/implement`.

## 2026-08-01: Steps name their footprint
Each Step names the files, symbols, and projects it touches. Green means those projects pass; only the last Step runs the whole suite.

## 2026-07-31: Plain language for people
Every sentence a skill puts in front of a person runs in plain language. Skill source stays dense for agents; people get words they already hold.

## 2026-07-31: Architecture reviews describe function
Each architecture-review candidate leads with what the affected functionality does and what triggers it, so a mixed room can read the card without opening the code.

## 2026-07-31: Refine keeps the room moving
Exploration runs in the background while the room grills, so people are not idle waiting on a code walk. A session ends with a Complete document in a fixed section shape, in its own folder under `.agents/refinements/`.

## 2026-07-30: Cheaper agents for decided work
Step agents, explorers, and researchers run at a pinned lower cost tier. Design and review work still uses your session's own model and effort. These skills assume an Opus-or-above session.

## 2026-07-29: Implement slices work into steps
`/implement` plans Steps and runs each in its own agent, so a large Spec fits one session. A halted run picks up where it left off.

## 2026-07-29: Add the refine skill
`/refine` takes Product, QA, and Development through a change on functional terms only. It writes a Refinement with a live HTML view.

## 2026-07-29: Grilling format and altitude
Grilling pins a fixed round format and classifies the subject as functional or technical so the altitude matches. One-answer items become declarations; silence accepts them.

## 2026-07-29: Remove the tdd skill
The tdd skill is gone from the plugin. Install checks and docs point at other skills instead.

## 2026-07-28: Grilling waits for exploration
A grilling session now waits until background exploration finishes before it asks questions that depend on that reading.

## 2026-07-26: Correct install and update steps
Install and update docs match how Claude Code treats third-party marketplaces: auto-update is off until you opt in, and updates need the qualified plugin id and the right scope.

## 2026-07-23: Issues live under .agents
Triage and wayfinder store issues under `.agents/issues/` instead of `.scratch/`. `migrate-doc-layout` can move a legacy tracker.

## 2026-07-22: Linear history after implement
`/implement` lands with rebase and fast-forward so the default branch stays linear, with no merge commit.

## 2026-07-20: Round-by-round grilling
Grilling asks a full round of frontier questions at once, then waits for answers. Skills that use grilling inherit that cadence.

## 2026-07-20: Fixed local tracker layout
Skills hardcode the local markdown issue tracker and a canonical `.agents/` layout for Specs, ideas, and related docs. `migrate-doc-layout` brings older repos into line.

## 2026-07-20: Install as a plugin
The repo is a Claude Code plugin and its own marketplace. Install with `/plugin marketplace add` and `/plugin install skills@mvdmio`.

## 2026-07-12: Add cleanup-specs skill
`/cleanup-specs` removes Spec, Plan, and Idea documents that have already been implemented.

## 2026-07-12: Initial skills catalog
The first ship of the skill set for Claude Code, covering implement, review, grilling, triage, wayfinder, and related workflows.
