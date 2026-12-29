# mvdmio Skills

A collection of software-engineering skills for Claude Code, distributed as a plugin. This context covers the vocabulary the skills use to talk about the documents they read and write, and about each other.

## Language

### Work documents

**Tracker**:
Where a repo keeps its Issues: local Markdown files in the repo, GitHub Issues, Jira, or any other system its **Tracker ref** describes. One per repo. A repo with no Tracker ref uses the local Markdown **Tracker template** as shipped.
_Avoid_: issue tracker, ticketing system, backlog

**Tracker ref**:
The repo's own description of its **Tracker**, at `.agents/refs/tracker.md`: which system it is, how each operation the skills name is carried out there, and which label or field holds each status. The repo owns it and may edit it freely; the skills follow it as written.
_Avoid_: issue-tracker.md, tracker config, tracker settings

**Tracker template**:
A starting **Tracker ref** the plugin ships for one system — local Markdown, GitHub Issues, or Jira — that `/setup` copies into a repo. Once copied it is the repo's own; later changes to the template do not reach it.
_Avoid_: baseline, preset, issue-tracker template

**Models ref**:
The repo's own choice of the model and effort each of the plugin's agents runs at, at `.agents/refs/models.md`, with a pointer line in the repo's `CLAUDE.md` or `AGENTS.md`. A row overrides that agent's pin on every dispatch; an agent without a row runs at its pin. Skills keep their own pins. Written and changed by `/setup models`; a plain `/setup` writes it with every agent at its pin when it is missing.
_Avoid_: model config, model overrides, models sheet

**Issue**:
One piece of work in the repo's **Tracker**, from a first rough thought to a finished **Spec**, carrying exactly one status: `needs-triage` (nobody has triaged it), `needs-info` (waiting on the reporter), `needs-grilling` (a person must decide the solution), `needs-human` (waiting on a secret or a manual test), `wayfinding` (it is a **Map**), or `ready-for-agent` / `ready-for-human` (it carries a Spec, for an agent or a person to build). A `needs-` status means it waits on something; a `ready-for-` status means it carries a Spec. Moving from one stage to the next updates the same Issue; finished or rejected work is closed. `/triage` may also give it a `bug` or `enhancement` category.
_Avoid_: Idea, ticket, card, work item, PRD

**Buildable**:
A proposed change whose Solution is clear enough that `/implement` can start without a further grilling session. `/triage` writes a Spec only when the change is Buildable.
_Avoid_: ready, agent-ready, clear solution

**Prototype**:
Throwaway code built to answer one design question — whether a state model holds up once pushed through real cases, or what a screen should look like. A **Spec** points at `.agents/prototypes/<slug>/`, or `.agents/prototypes/<context>/<slug>/` in a multi-context repo.
_Avoid_: spike, POC, demo, mockup

**Hillclimb**:
One effort to push one measured number in one direction by trying changes one at a time and keeping each only when the measurement shows it helped and the tests still pass. It starts once the number, its target, a minimum number of **Attempts**, any time limit, and a **Spend limit** when its measurement runs Claude sessions are agreed, works in its own worktree, and ends by landing on the **Base branch**. Hillclimbs on the same number share one folder at `.agents/hillclimbs/<slug>/` (`.agents/hillclimbs/<context>/<slug>/` in a multi-context repo).
_Avoid_: optimization run, perf drive, benchmark loop

**Attempt**:
One change a **Hillclimb** tries: a single idea, written by the **Climber**, measured against the commit before it, then kept as its own commit or reverted in full.
_Avoid_: iteration, experiment, trial

**Attempt log**:
The record of every **Attempt** on one measured number, in that number's **Hillclimb** folder beside its measurement script: one row per Attempt with its idea, its change, the number before and after, and whether it was kept or reverted. Committed and kept across Hillclimbs, so the reverted rows tell the next one which ideas are proven not to help.
_Avoid_: decision log (that is an ADR), decision.tsv, experiment log

**Spend limit**:
The most list-price dollars a **Hillclimb** may use on Claude sessions before it stops, agreed beside its time limit. Required, with no default, when the measuring command runs Claude sessions, as a benchmark or a **Replay** does. Checked after each measurement, the baseline included, against the measure script's running total, so one measurement always completes.
_Avoid_: budget, cost cap, usage limit (that is the plan's weekly limit)

**Spec**:
The body an **Issue** carries once its status is `ready-for-agent` or `ready-for-human` — problem, solution, **Verification steps**, user stories, implementation and testing decisions, and any **Stop rules** — replacing whatever the Issue said before. Its problem, solution, Verification steps, and user stories are written for the **Product reader**; the rest is written for a developer new to the repo. The input to `/implement`, held to the **Planning principles** so one run can build it with no one to ask. Written only when there is a change to implement; its Issue is blocked by another Issue when that one must land first. Work we will not do is not a Spec.
_Avoid_: PRD, plan, design doc

**ADR**:
A decision in force and the reason it holds, at `docs/adr/<NNNN>-<slug>.md`, stated as things stand today. It carries no history: how the decision got here lives in git. An option once chosen and later dropped appears only as a rejected option with its reason, and only when someone might propose it again.
_Avoid_: decision log, superseded ADR, partially superseded ADR

**Vision**:
What a project is for, who it is for, what it deliberately does not do, and the standing principles that settle choices that keep coming back, at `VISION.md`. In a multi-context repo the root file holds what is true everywhere, and a context with something of its own to say has a second one beside its `CONTEXT.md`. It speaks for the project, not for one person, and holds only lines the user explicitly agreed to. One decision with its reason is an **ADR**, a rule on how code is written belongs to the **Coding standards**, and planned work is an **Issue**.
_Avoid_: requirements, direction, roadmap, north star, product principles

**Chain**:
The set of ADRs that record one decision at different points in time — an older ADR marked superseded or partly superseded, or replaced in part by a newer ADR's body, together with the ADRs that replaced it. What a **Fold** merges.
_Avoid_: ADR history, supersession chain, lineage

**Fold**:
Merging the ADRs that record one decision at different times into a single ADR that states the decision as it stands, keeping the number of the newest.
_Avoid_: squash, consolidate, supersede

**Verification step**:
One check in a **Spec**'s How to Verify It section: what someone does on the running product, and what they should then see, written so a QA tester could follow it. Each of its setup conditions and expected results carries a mark: `(changes)`, it does not hold today and holds once the work lands, or `(already true)`, it should hold today. The **Validator** writes the marks and tries the `(already true)` ones before the Spec is written. The **Verifier** and `/implement` do not read them. The Verifier runs every Verification step in each **Iteration** of an implement run. A Spec where nothing changes for a person has none, and says so. Always written in full, never shortened to "step", so it stays apart from an **Implementation step**.
_Avoid_: Hand check, acceptance check, acceptance criterion, test case, manual test, QA script

**Stop rule**:
One line in a **Spec**'s Stop Rules section naming a limit the finished change must stay within for the Spec's own premise to hold: what is counted, over what scope, the threshold, and the figure measured before the Spec was written, kept as a record. The limit is a comparison with the base, both sides measured when the run verifies (a **comparing rule**), unless something other than that measurement requires a fixed number, which the rule then names. A count that falls outside it says the Spec described the code wrongly, so no **Iteration** can fix it. The **Verifier** checks every Stop rule in each Verify, and a broken one halts the run at once, leaving no **Halt record**. A Spec carries Stop Rules only when the session that settled it chose one; a Spec with none leaves the section out.
_Avoid_: stop condition, guard, abort rule, tripwire, sanity check

**Unstated claim**:
A claim a Spec treats as settled that it never states as a decision and that the code does not establish as fact.
_Avoid_: assumption

**Decision ticket** (everyday: **ticket**):
A child of a **Map** in the **Tracker** whose resolution is a decision — not a slice of a build to execute. The unit of claim and resolution. Distinct from a Spec, which an implement run builds.
_Avoid_: investigation ticket, implementation ticket

**Claimed**:
An Issue a session holds through the **Tracker**'s claim: a Decision ticket a `/wayfinder` session holds, or the Issue an implement run builds. Concurrent sessions skip it, and an implement run on an Issue another user holds stops. The claim stands until the Issue is resolved or closed, or the user clears it.
_Avoid_: in progress, locked, assigned, researching

**Fork**:
A place a `/wayfinder` effort could go two ways, and the one it takes changes what gets built. What the map charts.

**Focused**:
A grilling **Decision ticket** whose **Fork** is a tree: more than one question already nameable, or one-question forks that block each other.

**Small questions**:
A grilling **Decision ticket** that holds leftover unblocked one-question **Forks**, even when the subjects differ. Its title is Small questions.
_Avoid_: leftovers ticket, bundle, grab-bag

**Map**:
An **Issue** in status `wayfinding` whose body is the index of a `/wayfinder` effort — Destination, Notes, Decisions so far, fog — and whose children are its **Decision tickets**. Every Map ends in one or more Specs, so its Destination names the whole change those Specs will cover rather than which artifact the effort produces. How many Specs, and where one ends and the next begins, is decided only once no tickets remain — a ticket remains until it is resolved or ruled out of scope — and by a fresh `/wayfinder` session, not the one that resolved the last ticket: each Spec is a change that can land green and is worth shipping on its own, and one Spec may be blocked by another that must land first. The Map's own Issue becomes the first of those Specs; the rest are new Issues.

**State table**:
The table that closes every `/wayfinder` session: one row per **Decision ticket** of the **Map**, closed ones included, with its reference, name, and status. Built from a fresh list of the tickets, never stored in the Map's body.

**Context subfolder**:
The folder level, named for one context or `common`, that sits right after the kind folder in a work document's path in a multi-context repo — the `billing` in `.agents/prototypes/billing/<slug>/`. Distinct from a context's own folder, the one holding its `CONTEXT.md`.
_Avoid_: context folder, app folder

**Common**:
The folder that stands where a context's name would in a work document's path, in a multi-context repo, when the work belongs to no single context: it spans two or more contexts, or it touches code no context owns. `.agents/prototypes/common/<slug>/`.
_Avoid_: shared, global, cross-app

**Coding standards**:
A repo's own documents on how its code should be written — found by a search of the whole repo, `.agents/refs/` first, with `CODING_STANDARDS.md` and `CONTRIBUTING.md` always included when they exist. Each repo writes its own rules; the skills name where to find them, never what they say. A rule starts with `[judgement]` or `[hard]` to say how heavily a break counts; an unmarked rule is hard ([ADR-0079](docs/adr/0079-a-coding-standards-rule-is-hard-unless-marked-judgement.md)). A rule is one imperative line: a requirement for a kind of change, never one file, type, or Issue, with its exceptions and scope, and the story behind it left to git ([ADR-0081](docs/adr/0081-a-coding-standards-rule-is-one-short-line.md)). Distinct from the **Design principles**, which apply even when a repo documents nothing.
_Avoid_: style guide, conventions, coding-standards.md

**Standards health**:
The `/maintenance-doctor` pass that brings every **Coding standards** rule to one short line, deleting rules a check enforces, merging duplicates, and dropping stale ones, and reports the word counts before and after.
_Avoid_: standards audit, standards lint

**Steering file**:
A file that tells an agent how to work in a repo, apart from its **Coding standards**: an `AGENTS.md` or `CLAUDE.md` at any depth, a skill's `SKILL.md` and the files it links to, an agent definition file, and the host's global always-loaded agent files. A repo's own steering files are the ones its checkout holds, so the host's global files are never among them.
_Avoid_: instruction file, agent doc, prompt file

**Steering health**:
The `/maintenance-doctor` pass that checks the rules in a repo's own **Steering files**. It merges a rule that repeats another, fixes or drops a path to a file that no longer exists, and settles a contradiction between two rules when an ADR, the code, or a later commit shows which one holds. It reports every contradiction it cannot settle and every path it cannot judge.
_Avoid_: steering audit, agent docs lint, rule check

**Glossary health**:
The `/maintenance-doctor` pass that checks every `CONTEXT.md` a repo has. It deletes each entry whose word means the same in any codebase or names how the app is built, each section that is not the intro or `## Language`, and the usage or implementation text inside a kept entry. It reports what it deleted and every entry it was unsure about, which stays.
_Avoid_: glossary audit, glossary lint, context cleanup

**Pre-review check**:
A command a repo's `AGENTS.md` or `CLAUDE.md` names on a line that starts `Pre-review check:`, with `<base>` standing for the base branch. It lists the **Coding standards** breaks it can find in what the branch adds, and exits non-zero when it lists any. It holds the mechanical rules a **Hard violation** most often cites, so an **Implementer** fixes them in a few turns instead of an **Iteration**. A repo without the line has none, and the run goes straight to Review.
_Avoid_: lint, precheck, pre-commit check

### Communication

**Writing bar**:
The standard every piece of text a skill puts in front of a person is held to, set by `/technical-writing`: pitched at a developer who does not know this repo, with no em dash, en dash, or semicolon, and none of the AI tells its `UNSLOP.md` lists.
_Avoid_: plain language, style guide, house style, readability

**Product reader**:
Someone who knows the product but not its code — a QA tester, a product owner. The reader of the part of a **Tracker** document that says what is wrong and what changes: a **Spec**'s problem, solution, **Verification steps**, and user stories, a `needs-` **Issue**'s motivation and goal, a **Map**'s Destination. That part names only what this reader sees on the product, in words `CONTEXT.md` defines; the rest of the document keeps the developer reader of the **Writing bar**.
_Avoid_: QA reader, business reader, non-technical reader, end user

**Definition site**:
Text whose job is to fix the meaning of a term — a `CONTEXT.md` entry, a glossary heading, an ADR passage that coins a name. The one place precision outranks the **Writing bar**, because careful words paid once are what make the shorthand safe to use everywhere else.
_Avoid_: definition block, glossary entry

**Gloss**:
The plain-words introduction a skill gives its own vocabulary the first time that vocabulary appears — "the frontier (the questions I can ask now)". What buys a skill the right to use a term it defined rather than spelling the idea out every time.
_Avoid_: definition, footnote, explainer, aside

**Explanation**:
What an `/explain` run makes: a written walkthrough or a diagram drawn with text characters in the chat, or a self-contained HTML page or narrated video in a temp folder outside any repo. Distinct from an **Explainer**, the opening sentences of a grilling **Question**.
_Avoid_: explainer, explainer video, visual

### Sessions

**Driving session**:
The main agent session a user invokes a skill in: the one that talks with the user and dispatches the skill's sub-agents.

**Design tree**:
The shape a `/grilling` session maps: every decision branching into the decisions that hang off it.

**Round**:
One batch of questions a Driving session puts to the user at once, covering the whole frontier, followed by a wait for answers.

**Frontier**:
Every decision on the Design tree whose prerequisites are already settled — what a Round can ask without guessing at answers it hasn't heard. An empty frontier ends the session.

**Question**:
A frontier item with more than one defensible answer, where a different answer visibly changes what gets built. Numbered `Q1`, `Q2` continuously across a session, and separated from the next Question by a `---` line. Its options are lettered `a`, `b`, `c` only when the answers are a small closed set; otherwise it carries none, is answered in prose, and is worded so "yes" accepts its recommendation.
_Avoid_: open question — that is a parked item, not a live Question

**Explainer**:
The one to three sentences opening every Question, saying what the question is about and what rides on the answer. Written for someone who has never seen the thing being asked about. Distinct from a **Gloss**, which introduces a skill's own vocabulary rather than the subject matter.
_Avoid_: framing sentence, preamble, context

**Scenario table**:
The table following the Explainer of every Question that defines or names a term: one row per situation the term would be used in, at least one on its boundary, each showing how the term reads there. Lets the user correct a definition against cases rather than wording.
_Avoid_: example table, scenario list

**Declaration**:
A frontier item with one defensible answer, reasoned out and stated flat rather than asked. Numbered `D1`, `D2` continuously across a session, one per line; silence accepts it.
_Avoid_: assumption

**Read-back**:
The closing round of a `/grilling` session once the Frontier is empty: the settled design restated in plain sentences, walking every surface and case the change touches, with no Questions and no new Declarations, ending in the ask for confirmation that we have reached a shared understanding. No Spec, ADR, or code is written before that confirmation.
_Avoid_: recap, summary, closing round, confirmation round

**Explorer**:
The read-only sub-agent (`skills:explorer`) a **Driving session** dispatches with named fact questions about the code, and which answers with a report.
_Avoid_: scout, researcher, background reader

**Direction**:
One of the very different ways to tackle a vague problem that a `/brainstorm` run lays out side by side — a pitch, how it works, what it costs, what it is best at, and its biggest risk. Each comes from its own angle, so the set spreads rather than clusters. A Direction the user keeps becomes an Issue in `needs-grilling`; the rest are dropped with their reason. When the user stops without keeping one, none is dropped: every Direction shown goes to the Open questions of one Issue. Distinct from an option, which is one lettered answer inside a Question.
_Avoid_: option, approach, alternative, candidate

**Altitude**:
How deep a Round grills: high on goals, behaviour, and edge cases, low on technology and structure. A session starts high and goes low once the goal is clear enough to judge a candidate option against it. Raised by turning Questions into Declarations, lowered when the user asks for detail. It bottoms out at the functional decisions, which stay Questions however high it goes.

**Grilling profile**:
One person's **Habits** in one repo, learned only from their grilling sessions in that repo and kept there at `.agents/refs/profiles/<name>.md`, so it travels with git to everyone who works there. The same person may have different Habits in different repos. A grilling session reads every profile in the repo to predict which option each person would pick. A profile changes only when a person types `/maintenance-learn-habits`.
_Avoid_: user profile, preferences, persona, agent memory

**Habit**:
A pattern in how one person answers grilling **Questions**, stated as a rule that names the kind of question it applies to — such as widening a change to every related area when asked where it should stop — with how many sessions support it and when it was last seen. A corrected fact about the domain is not a Habit; it belongs in the glossary or an ADR.
_Avoid_: preference, tendency, pattern, choice

**Owned file**:
A file this git repository contains in its working tree as its own file. Not a cached plugin copy, and not a file in the user config tree.
_Avoid_: in-scope file, workspace file

**Retrospective**:
Suggestions for the agent's environment drawn from a **Window** of past sessions, never from one session alone. **High-priority** suggestions for **Owned files** are applied without asking, and a **Structural fix** is filed as an Issue; everything else appears only in the summary, including suggestions for files this repository does not own. You start one by typing `/maintenance-retro`, usually in a clean session; no skill starts one.
_Avoid_: postmortem, wrap-up, retro as a meeting

**Window**:
The past sessions in this repo that one `/maintenance-retro`, `/maintenance-learn-habits`, or `/maintenance-prune-agent-docs` run reads, on every host. Named in the argument as free text, such as `past week` or `last 50`; with no argument, the last 100. A `/maintenance-learn-habits` Window counts only grilling sessions. A `/maintenance-retro` or `/maintenance-prune-agent-docs` Window counts every top-level session and must hold at least three.
_Avoid_: range, batch, session list

**Lesson**:
One thing a **Retrospective** could fix in the agent's environment, shown by a session. Two sessions show the same Lesson when one rule or check would have prevented both. A Lesson is acted on only when at least three sessions in the **Window** show it; the count is sessions, not occurrences.
_Avoid_: finding, pattern, insight

**Library skill**:
A skill that neither a person nor the agent can start on its own: other skills read its `SKILL.md` from disk and follow it as one of their steps. It is missing from the slash menu, and its description is never in the agent's context. `/grilling`, `/domain-modeling`, `/technical-writing`, `/to-spec`, and `/validate-spec` are Library skills.
_Avoid_: helper skill, internal skill, hidden skill, sub-skill

**Maintenance skill**:
A skill a person types now and then to keep a repo's documents and agent setup in shape, as opposed to building a change, finding one, or setting a repo up. Its name starts `maintenance-`.
_Avoid_: upkeep skill, housekeeping skill, cleanup skill

**High-priority**:
A **Retrospective** suggestion whose pain will recur every turn or every session, from a **Lesson** at least three sessions show. Includes a judgement-call coding standard, a new check that only configures a tool the repo already runs, and the rule a **Correction** points to.
_Avoid_: mechanical-only, severity

**Correction**:
A change a session made to code, or to a **Verify skill**, that existed before that session started, where the session also shows the old code was wrong — the user said so, a bug was being fixed, a test failed, or a review flagged it. Code written earlier in the same session is not a Correction, however soon it was fixed; neither is a change that follows a changed requirement. Who wrote the old code, a person or an agent, does not matter. A **Retrospective** turns Corrections into a Coding standards rule only when the fix points to a pattern future code could repeat and three sessions show that **Lesson**.
_Avoid_: fix, bugfix, regression

**Structural fix**:
A change to the shape of a repo's code, wider than one type, that makes the mistake behind a **Correction** impossible to repeat: a boundary, one shared path in place of copies, a module split. It names every other place the corrected pattern still lives, because the next agent copies what it finds. A **Retrospective** files it as an Issue in `needs-grilling`, category `enhancement`, rather than applying it, together with any check the lesson needs that takes new code.
_Avoid_: refactor finding, architecture fix, rearchitecture

### Execution

**Planner**:
The sub-agent (`skills:planner`) that starts an implement run: it walks the code, slices the Spec into **Implementation steps** by `skills/implement/STEPS.md`, commits the Implementation step files, and returns a one-line-per-Implementation-step index. It writes no code.
_Avoid_: slicer, architect

**Implementation step**:
One slice of a Spec that a single fresh **Implementer** builds on an implement run's first **Iteration**, recorded as a file under `.agents/runs/<slug>/` with what to build, a **Footprint**, the **Coding standards** rules and **Design principles** that apply to it copied word for word, acceptance criteria, and, once built, an Outcome. Implementation steps run in number order, and each reads the Outcomes of the ones before it. About two in three Specs are one Implementation step, and the **Planner** still slices them. Review and Verify judge all Implementation steps together, never one alone. Always written in full, never shortened to "step", so it stays apart from a **Verification step**.
_Avoid_: Step, task, ticket, phase, slice

**Footprint**:
The **Planner**'s guess, in an **Implementation step** file, at where that Implementation step's work lands: the files, the symbols in them, and the projects that must stay green. The **Implementer** starts from it, and where the code disagrees, the code wins and the drift goes in the Implementation step's Outcome.
_Avoid_: scope, file list

**Iteration**:
One pass of an implement run's loop over the whole Spec: Implement, then Review, then Verify. A **Hard violation** from Review ends the Iteration before Verify; a Verify finding, or a refused landing commit at the land, ends it after; a **Judgement call** ends nothing. The next Iteration starts at Implement with those findings and any Judgement calls so far. The first Iteration's Implement builds the **Implementation steps** in order; a later one's fixes the findings. The first Iteration's Review reads the whole change; a later one's reads only that Iteration's fix. A run lands when one Iteration passes both, and halts when its third does not. A resume counts from the first Iteration again, with three to spend. A **fixing Iteration** starts from findings: every Iteration after the first, and the first of a resume from a **Halt record**. Its Implement fixes them, and its Review reads only the fix. Any other is a **building Iteration**.
_Avoid_: round (a grilling term), cycle, attempt (a Hillclimb term)

**Halt record**:
The file an implement run commits to its run folder when it halts with findings: its third **Iteration** ended on a **Hard violation** or a Verify finding, the Verify after the land's rebase failed in that Iteration, or the land's landing commit was refused in it. It holds what the next **Implementer** needs: the findings word for word, the **Judgement calls** held, the findings declined with their reasons, and the **Deviations** so far. A resume hands it to the first Iteration's Implementer, and commits made after it count as progress, so a finding they already answer needs no fix. A later halt with findings replaces it. A halt with no findings, a broken **Stop rule** among them, leaves none.
_Avoid_: halt report, halt file, resume state, checkpoint

**Implementer**:
The sub-agent (`skills:implementer`) that does the Implement part of an **Iteration**, under `/implement`. On the first Iteration a fresh one builds each **Implementation step**, appends its Outcome to the Implementation step file, and marks it done; on each later Iteration one fresh Implementer fixes every Verify finding it was handed, and fixes or declines each **Hard violation** and **Judgement call**, with a reason for each decline. It builds what it touched, runs the tests closest to its change, commits, and returns a fixed four-line report.
_Avoid_: Step agent, coder, worker

**Verifier**:
The sub-agent (`skills:verifier`) that does the Verify part of an **Iteration**: it reads the Spec against the diff, builds and runs the whole test suite, and runs the Spec's **Verification steps**, driving the app through the **Verify skill** when the change alters a running surface. It changes no code, and corrects the Verify skill only where the skill steered it wrong. It reports `passed`, the findings that send the run back to Implement, or a broken **Stop rule**, which halts the run. The land dispatches a fresh one when its rebase brought in a file the run's own change also touches; that one still builds and runs the whole suite, but runs only the Verification steps whose journey reads a path the rebase brought in.
_Avoid_: Checker, Prover, tester, QA agent

**Climber**:
The sub-agent (`skills:climber`) that writes one **Attempt** of a **Hillclimb**. It gets one idea, changes the code in the Hillclimb's worktree, builds, runs the tests nearest its change, and leaves the change uncommitted. The Driving session measures it and keeps or reverts it, so the Climber never judges its own change.
_Avoid_: attempt agent, hillclimber, worker

**Validator**:
The sub-agent (`skills:validator`) that checks a Spec `/to-spec` has just drafted. It works from the draft's path, corrects facts in that file, and tries on a clean copy of the default branch everything the Spec says is already so: each `(already true)` part of a **Verification step**, each **Stop rule** figure, and each claim about an outside service. It records each result in Further Notes and returns the report of corrections, failed checks, and open questions. A **failed check** is a tried part that does not hold and that no fact corrects, or a fixed Stop rule limit the default branch already breaks. A person decides it, and a fresh Validator checks the rewritten draft. `/to-spec` writes the corrected Spec to its Issue in one update once a report names no failed check.
_Avoid_: spec checker, spec reviewer, linter

**Cold reader**:
The sub-agent (`skills:cold-reader`) that `/to-spec` hands a Spec draft before the **Validator** sees it, with the draft's path as its only input: no repo, no conversation. It retells in plain words what the Spec says will change and be built, and names each place it had to guess between two readings. The Driving session, which knows what was decided, rewrites the draft wherever the retelling differs.
_Avoid_: explainer, spec explainer, fresh reader, explain-back agent

**Reviewer**:
The sub-agent (`skills:reviewer`, pinned to Opus) that `/code-review` dispatches once per axis — Standards and Spec — in parallel, each starting fresh, or for one axis alone when the caller names it. An implement run's Review is the Standards axis alone. It reads the changes since the fixed point and reports findings; it fixes nothing.
_Avoid_: review agent, critic, review bot

**Re-review**:
A `/code-review` the user asks for again, in the same conversation, on a branch it has already reviewed. Its Standards axis reads only the commits since the commit the last review read, and both axes judge each earlier finding as fixed or still open rather than raising it again. The Review of an implement run's **fixing Iteration** is not a Re-review: its caller hands the findings itself.
_Avoid_: second pass, follow-up review, round (a grilling term)

**Design principles**:
The fixed set of judgement calls in `skills/code-review/PRINCIPLES.md` — boundary discipline, type system discipline, idempotent operations, and the rest — that the Standards axis of `/code-review` applies on top of a repo's **Coding standards**, even when a repo documents nothing. A documented repo standard always wins over a principle. The **Planner** copies the ones that bear on an **Implementation step** into its Implementation step file, and the **Reviewer** judges by all of them.
_Avoid_: smell baseline, best practices

**Hard violation**:
A Standards finding that breaks a rule the repo's **Coding standards** write down and do not mark `[judgement]`, or a **Judgement call** that names a defect: a wrong result, a crash, or lost data. A finding that a decision in the Spec's Implementation Decisions or Testing Decisions explicitly mandates is a **Judgement call** instead. In an implement run, a Hard violation is the only Review finding that sends the run into another **Iteration**.
_Avoid_: blocker, must-fix, error

**Judgement call**:
A Standards finding that is not a **Hard violation**: every **Design principles** finding that names no defect, and a break of a Coding standards rule that starts with `[judgement]`. In an implement run it never starts an **Iteration** of its own. It goes to the next Implementer when another Iteration runs anyway, and otherwise into the final report unfixed.
_Avoid_: nit, suggestion, soft finding, consider

**Planning principles**:
The fixed set of judgement calls in `skills/to-spec/PRINCIPLES.md` — leave the implementer nothing to ask, fit one run, experience first, explain the number, and the rest — that a **Spec** is held to. `/grilling` recommends by them, `/to-spec` writes to them, and the **Validator** reports a miss as an open question. Distinct from the **Design principles**, which judge code.
_Avoid_: process principles, spec rules

**Fixer**:
A `general-purpose` sub-agent a **Hillclimb**'s Driving session sends, at its own model and effort, to fix what its final review found: a **Spec fixer** with the Spec axis's findings, then a **Standards fixer** with the Standards axis's findings, each starting fresh. An implement run has no Fixer: the next **Iteration**'s **Implementer** fixes what the last one's Review or Verify found.

**Base branch**:
The branch the session was on when `/implement` started, read again on a resume. The run branches from it, is reviewed and verified against it, and lands back on it. It is the repository's default branch only when the session started there.
_Avoid_: master, main, default branch, trunk

**Target repository**:
The one repository that holds a Spec's whole change, when it is not the repository whose **Tracker** holds the Issue. The Spec names it on a `Repository:` line, as a path relative to the root of the Issue's own repository. A Spec that changes files in both repositories has no Target repository, and neither does one that changes only the Issue's own.
_Avoid_: sibling repository, other repo, second repository

**Landing commit**:
The one commit an implement run leaves on the **Base branch** when it lands: the whole run's change, named after what it does, carrying the Issue's closing reference. It replaces every commit the run made along the way — the Spec copy, the plan, each **Implementation step**'s, and each Iteration's — so none of those stays on the Base branch, and it holds no run folder.
_Avoid_: squash commit, land commit, cleanup commit, merge commit

**Base check**:
How the **Verifier** settles whether a test that fails on the run's branch fails on the **Base branch** too, at a commit its report names. A **real check** runs the test there. A later Verify of the same implement run may instead **reuse** an earlier real check, running nothing on the Base branch.
_Avoid_: base re-run, base re-check

**Green**:
Zero failures in the **Verifier**'s run of the whole test suite, measured against the **Base branch**: a failure that also fails on the Base branch at the merge-base is a Deviation to report, not the run's to fix, and does not block landing. A later Verify of the same run reuses an earlier **Base check** of a failing test when it fails with the same message and nothing it reads changed on the Base branch since the commit checked; any doubt means a **real check**. A test that passes on the Verifier's one re-run is a flake, reported the same way.
_Avoid_: passing, all tests pass, mostly green

**Deviation**:
Anything an **Implementer** or **Verifier** reports that the Driving session carries forward without acting on: a contradiction with the Spec, a change a later **Implementation step** must know about, a failure left red because the Base branch already fails it, a flaky test, a Verification step skipped for what it needs, a missing **Verify skill** among them, or a Verify skill corrected.

**Spec-bound dispatch**:
A sub-agent whose assignment is a document decided before it was dispatched — a Spec, a research question, an **Attempt**'s idea. Its agent file pins a cheaper model and a fixed effort, which a repo's **Models ref** may override, because the scope of the work was already settled: the **Planner**, the **Implementer**, and the **Verifier** run on Sonnet. Its opposite carries design or review judgement: the **Reviewer** and the **Judge** are pinned to the model and effort that judgement needs, while a **Fixer** or a fan-out agent runs at the Driving session's own settings.
_Avoid_: cheap agent, worker, low-tier agent

**Merge risk**:
How hard a change is to undo once it lands, and what it would affect if it went wrong. It says whether reverting the change's commits restores the old behaviour — and when it does not, what stays changed after the revert, such as data written, a migration run, or a release published — and names who or what would notice if the change went wrong. The closing section of every pull request description `/pr` shapes; `/pr` works it out from the diff.
_Avoid_: merge danger, one-way door, two-way door

**Benchmark mode**:
The state of an `/implement` run the `benchmark/` runner starts to measure what it costs: `SKILLS_BENCHMARK=1`, named in the session's system prompt. The claim and every push become no-ops that write one line to a log, and every other part of the run goes as it does in production. Compared with what the run does, it changes only whether the run reaches outside the checkout.
_Avoid_: dry run, test mode, simulation

**Recorded run**:
One `/implement` run in **Benchmark mode** on a chosen Spec that keeps what a later rerun needs: every commit the run made, each sub-agent dispatch's prompt and the commit it started on, and each dispatch's cost and verdict. Its commits outlive the **Landing commit**, which a production run would squash them into. A real session log is not a Recorded run, because its run's commits are gone.
_Avoid_: fixture run, golden run, snapshot, trace

**Replay**:
One sub-agent dispatch from a **Recorded run**, run again with the same prompt on the same commit, possibly under changed skills. It yields that dispatch's cost and verdict alone, while every other dispatch of the run keeps its recorded figures. A fresh run of the whole Spec is not a Replay.
_Avoid_: rerun, re-dispatch, playback

**Covered file**:
A tracked file a `/maintenance-prune-agent-docs` run inventories and sorts: the root `AGENTS.md` or `CLAUDE.md`, a project skill in the host's project skill folder, a **Coding standards** document, or another text document the root file links or names by path. Never an ADR, a `CONTEXT.md`, a global agent file of the host, or a skill a repo ships as a plugin. Distinct from a **Steering file**.
_Avoid_: pruned file, agent-facing file, target file

**Held file**:
A **Covered file** or tool configuration that has uncommitted changes when a `/maintenance-prune-agent-docs` run starts. The run neither edits nor deletes it, and its report names it.
_Avoid_: locked file, dirty file, skipped file

**Instruction set**:
One of the three selections of a repo's agent-facing text that a `/maintenance-prune-agent-docs` eval builds a task under. A, all text, holds the root `AGENTS.md` or `CLAUDE.md`, the docs it links to, and the project skills; B, domain, drops the project skills; C, minimal, keeps the root file alone. Every `CONTEXT.md` and the **Coding standards** are in all three.
_Avoid_: arm, variant, ablation, config

**Described task**:
A `/maintenance-prune-agent-docs` eval task with no shipped commit behind it: when no closed Issue fits, the user names it in their own words, or as an Issue no commit landed. It starts from the commit the run started on, and its **Judge** has no shipped diff or tests to compare against.
_Avoid_: custom task, manual task, invented task

**Replicate**:
One fresh headless session that builds one eval task under one **Instruction set**, capped in dollars, in a throwaway repo whose only commit is the task's start tree as that set leaves it. `/maintenance-prune-agent-docs` runs three per task and set. A **Replay** reruns a single sub-agent dispatch of a **Recorded run** instead.
_Avoid_: trial, sample, run, replay

**Judge**:
The sub-agent (`skills:judge`, pinned to Opus) that scores one **Replicate** out of 10 and names its failures, from a single stripped file: the task, the Replicate's diff and build and test result, and the diff that shipped the task, which a **Described task** lacks. It never learns the **Instruction set**, sees the other Replicates, or reads the repo.
_Avoid_: grader, scorer, evaluator, Reviewer

**Usage guard**:
The rule that a `/maintenance-prune-agent-docs` eval never deletes a file that at least three sessions in the **Window** read or invoked, whatever the scores say.
_Avoid_: usage floor, keep rule, safety net

**Verify skill**:
The project skill at `.claude/skills/verify/` in the consuming repo that drives its app the way a user does: launch, doctor, drive, evidence, and cleanup, with a feature map holding one recipe per user-facing feature. Named `verify`, so it replaces Claude Code's bundled `/verify`. In a repo with a `CONTEXT-MAP.md`, each context with a running surface keeps its own under that context's folder. Written and kept current by `/setup verify`; a **Verifier** corrects it only where it steered it wrong.
_Avoid_: run recipe, verification skill, driver skill, control skill, smoke script

**Hunt axis**:
One kind of improvement a hunt run looks for, with its own evidence bar. A `/hunt-codebase-improvements` axis is a kind of fault in the code: state bugs, cruft, outbound calls, UI polish, performance, CI time, scheduled jobs, scaling needs, security, payments, or operations. A `/hunt-application-improvements` axis is one kind of person meeting the locally running app from outside: the impatient one, the skeptic, the slow-connection user, the non-native English speaker, the breaker, the attacker, the search crawler, the keyboard user, the design reviewer, or the privacy reviewer.
_Avoid_: audit, lens, dimension, check type, viewpoint, persona, First user

**Hunter**:
The sub-agent a hunt run sends along one **Hunt axis**, or along the user's free-form instructions. It reports findings with their evidence and changes no file. A `/hunt-codebase-improvements` Hunter reads the code. A `/hunt-application-improvements` Hunter plays its axis's person and sees only what that person can see, never the repo.
_Avoid_: auditor, scanner, axis agent, tester, QA agent
