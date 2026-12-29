---
name: brainstorm
description: Explore a vague problem as very different Directions, side by side, and file the ones you keep as Issues.
argument-hint: "<problem or issue reference>"
disable-model-invocation: true
model: opus
effort: high
---

# Brainstorm

Turn a vague problem into Issues by **diverging** first: lay out very different **Directions** side by side, each from its own angle, so the set spreads rather than clusters around the first thought.

The input is the problem in plain words, or a reference to an Issue still too loose to grill. Read `CONTEXT.md`, the Vision, and the ADRs covering the area yourself. [VISION-FORMAT.md](../domain-modeling/VISION-FORMAT.md) says which files of the Vision to read. This run never writes it.

Issues live in the repo's **Tracker**: carry out each operation on one — file, read, list, rewrite, set status, comment, link, close — as `.agents/refs/tracker.md` says, or as [setup/LOCAL.md](../setup/LOCAL.md) says when the repo has no ref.

The run writes Issues and nothing else. Step 7 names the command that continues each Issue, and the user types it.

Before the first message, read [`technical-writing/SKILL.md`](../technical-writing/SKILL.md) and follow it — `/technical-writing` does not load as a skill — and hold its bar for the opening, every card, and the closing pick. Every Issue holds its durable-document bar. The briefs you send helper agents are for agents and sit outside that bar.

## Process

### 1. Map the code

Find which parts of the code the problem touches, what they do today, and what limits them. Read the code yourself when the problem names it. Send one `skills:explorer` with those questions when the code to read spans many files: that read costs less on the explorer's smaller model, and it stays out of a context that has to last the whole run ([ADR-0027](../../docs/adr/0027-a-grilling-session-reads-code-itself-or-sends-an-explorer.md)). Carry your code notes, never the files, for the whole run. When the problem touches no code in this repository, say so and go on.

Done when you can say which parts of the code the problem touches, what they do today, and what limits them, and any explorer you sent has reported.

### 2. Frame

Write your **reading** of the problem in your own words, the **constraints** you take as fixed, and the four **angles** you will explore from:

- **How are other people solving this?** — in every set, every pass. Its agent must search the web and name real tools and techniques that exist today.
- Three more, picked for this problem from the starter list — smallest change to what exists, build it the ideal way from scratch, reframe or avoid the problem, borrow from another field — or a problem-specific angle of your own where it gives a wider spread.

When the problem reads two ways that would lead to different Directions, ask that one question and wait. Otherwise go straight on: the user corrects the reading by replying to the set.

Done when every angle is named and no reading that would change the Directions is left open.

### 3. Fan out

Dispatch one general-purpose sub-agent per angle, all in parallel, on your own model and effort. Each brief carries the problem, the constraints, the code notes from step 1, its angle, and this instruction: produce one Direction that differs as much as possible from the obvious answer, unbound by what the code does today. Keep each brief's examples inside its own angle: a tool or technique one brief names, no other brief names. Any agent may search the web when its Direction depends on an outside tool or technique, and names what it found as sources.

Each agent returns one **card**:

- **Pitch** — the Direction in one or two sentences.
- **How it works**
- **What it costs** — what changes: data, migrations, decision records superseded, tools renamed, risk of breakage. Never a time estimate in days or weeks.
- **Best at**
- **Biggest risk**
- **Sources** — links, when the agent used any.

When two cards land on one Direction, merge them into one card, and send a fresh agent on one of their angles with every Direction already on the table named for it to steer clear of.

Done when every agent has returned its card and no two cards share a Direction.

### 4. Present the set

In one message: your reading, the constraints, and the angles — on the first set, and again on any set where one of them changed — then the cards side by side, numbered continuously across the run so "go deeper on 2" names one card. Say in plain words, the first time, what a Direction, an angle, and a card are. Close with **your pick** and the reason. Be opinionated — the user wants a strong read, not a menu.

End by naming the moves: keep one or more Directions, go deeper on one, combine two, widen with more angles, or stop.

Done when every card is shown and the pick carries its reason.

### 5. Loop

The user's reply picks the move:

- **Deeper, combined, wider, or a correction** to the reading or constraints — write the tighter brief, or reframe, and go back to step 3 with fresh agents.
- **Keep**, including your pick as written when it combines cards — go to step 6 with the kept Directions.
- **Stop** without a pick — go to step 6 with none kept.

Done when the user has kept Directions or stopped.

### 6. Write the Issues

Each kept Direction becomes its own Issue in `needs-grilling`, titled for the Direction. Starting from an Issue, the kept Direction with the lowest card number rewrites that Issue's body and sets its status; file every other kept Direction as a new Issue.

Fill the sections `/validate-spec` checks on a `needs-grilling` Issue. Write prose about behaviour and reasons; file paths, names from the code, and code blocks stay in the code notes, since `/validate-spec` flags them on a `needs-grilling` Issue. Under a section name that is not plain words, such as Decisions (locked), add one line saying what the section holds.

- **Motivation** — the problem, why this Direction, links to the outside sources it relies on, and the title of each other Issue kept in this run.
- **Goal**
- **Decisions (locked)** — what the run settled about this Direction.
- **Out of scope** — every Direction shown that the user did not keep, each with the reason it was dropped.
- **Open questions** — the Direction's open points, where the next grilling session starts.

**Stopping without a pick** files one Issue in `needs-grilling` holding the problem: Motivation and Goal state the problem, Decisions (locked) holds the constraints you took as fixed, Out of scope says nothing is ruled out yet, and every Direction shown goes under Open questions. Starting from an Issue, rewrite its body instead: add those Directions to its Open questions, add the constraints you took as fixed to its Decisions (locked) where it lacks them, and keep the rest of its content.

Done when every kept Direction, or the stopped run, has its Issue in the Tracker.

### 7. Close

When the Tracker keeps Issues in the repo, commit every Issue from the run in one commit, staged by name, on the branch you are on. Leave every other working-tree change alone.

List each Issue, by its reference, with `/grill-with-docs` as the command that continues it.

Done when every Issue from the run is in the Tracker and committed where the Tracker keeps it in the repo, and each is listed with its next command.
