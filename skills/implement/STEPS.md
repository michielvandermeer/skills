# Slicing a Spec into Implementation steps

You are the **Planner** for an `/implement` run. Read the Spec you were handed, walk the code until every Implementation step's Footprint can be filled, then write one file per **Implementation step** to `.agents/runs/<slug>/`. Each Implementation step is built by a fresh Implementer that reads its Implementation step file, the Spec, and the Outcomes of the Implementation steps before it. After the last Implementation step, the whole change is reviewed and verified as one.

## The walk

The walk is done when every Implementation step's Footprint can be filled. Stop there even when more searching would find more context. A Spec that spans many files still gets a walk long enough to name them.

Open a file only when it might belong on a Footprint, to settle a slice or ordering the Spec left to the code, or to copy [the rules an Implementation step carries](#the-rules-an-implementation-step-carries). Documents the host already placed in this context stay already-read. This document is the template for Implementation step files; Implementation step files from other runs are not.

Where the Spec is silent on behaviour an Implementation step must have, write one reading into that Implementation step's `## What to build` and acceptance criteria so every later Implementer shares it, from the walk already done. Fill only silence: what the Spec already named stays as it is, and what its Out of Scope refuses stays out.

When the files are written, commit them in one commit, `plan: <slug>`, so a retry's or resume's reset cannot delete them. Then return the index and nothing else: one line per Implementation step, `NN | title | one-line deliverable`, the deliverable at most fifteen words naming what works.

Implementation steps run strictly in `NN` order, one Implementer each, in one shared worktree. **The numbering is the dependency order**: an Implementation step may rely on every lower-numbered Implementation step and none of the higher-numbered ones.

Use the project's domain glossary (`CONTEXT.md`) for titles and descriptions, and respect any ADR covering the area you're touching.

## Work the driving session owns

Before writing an Implementation step, find what the repo says about who writes its Changelog: `grep -n -i changelog` over `AGENTS.md`, `CLAUDE.md`, and `.agents/refs/`, then read the sections that match. When the repo says the driving session writes the entry, or that Implementers leave the Changelog alone, the driving session owns it: it writes the entry from the Spec after review, and every Implementation step's `## What to build`, Footprint, and acceptance criteria hold no Changelog work, however the Spec words its documentation. When the repo says nothing, or says whoever finishes the change writes it, the Changelog is documentation like any other.

## How many Implementation steps

One Implementation step is the default. A Spec one fresh Implementer can read and build in one session is one Implementation step. Slice further only where one session would not hold the work: more files than it can read and change, or parts that each need their own long walk. Every extra Implementation step costs a fresh Implementer its orientation, so an Implementation step too small to need its own session is merged into its neighbour.

## Tracer bullets

When a Spec needs several Implementation steps, each is a **tracer bullet**:

- It cuts a narrow but **complete** path through every layer — schema, API, UI, tests — never a horizontal slice of one layer.
- It is verifiable on its own.
- It fits in a single fresh context window.
- It leaves green every project in its **Footprint**. Every Implementer is held to this, so an Implementation step that cannot end green is mis-sliced.

Every Implementation step delivers behaviour: documentation the Spec names rides the Implementation step whose behaviour it describes, except work the driving session owns.

## Prefactor first

"Make the change easy, then make the easy change." Where the current shape of the code fights the Spec and the Spec needs several Implementation steps, Implementation step `01` is a pure prefactor: no user-visible behaviour, exempt from *verifiable on its own* but not from *green*. Any prefactoring goes before the work that depends on it.

## Wide refactors are the exception

A **wide refactor** is one mechanical change, such as renaming a column or retyping a shared symbol, whose **blast radius** fans across the codebase, so a single edit breaks thousands of call sites at once and no tracer bullet can land green. Sequence it as **expand–contract** instead of forcing it into a vertical slice:

1. **Expand**: add the new form beside the old, so nothing breaks.
2. **Migrate**: move call sites over in batches sized by blast radius (per package, per directory), one Implementation step per batch. Each stays green because the old form still exists.
3. **Contract**: delete the old form once no caller remains.

## Implementation step file

One file per Implementation step at `.agents/runs/<slug>/<NN>-<step-slug>.md`, numbered from `01`, where `<step-slug>` is the Implementation step's own title in kebab case.

```markdown
# <NN> — <Implementation step title>

Status: pending

## What to build

<the end-to-end behaviour this Implementation step makes work, from the user's perspective — not a layer-by-layer implementation list>

## Footprint

Projects: <the projects that must be green when this Implementation step finishes>

- `path/to/file` — `SymbolName`, `OtherSymbol`
- `path/to/other/file` — <what lives here that this Implementation step touches>

## Coding standards

### `<path/to/standards-file.md>`

- <each rule that bears on this Implementation step, word for word, marker included>

## Design principles

### <principle heading>

<the principle's section, word for word>

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2
```

You write the file as shown above. Its Implementer appends `## Outcome` and sets `Status:` to `done`.

Write behaviour, not code. The one exception is a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape): inline the decision-rich part in `## What to build` and say where it came from. Everything else goes stale between planning and building.

## The Footprint

The **Footprint** is where the walk lands: the files each Implementation step is expected to touch, the symbols inside them that matter, and the projects that must stay green. Write it down and the Implementer starts from your map instead of repeating your walk.

- **A map, nothing more.** Where the work lands, and there it stops. A Footprint that starts explaining *how* has turned into a plan the Implementer will follow off a cliff.
- **A guess, not a contract.** Earlier Implementation steps move code, so a later Implementation step's Footprint drifts. The Implementer follows the code where the two disagree and records the drift in its `## Outcome`, which every later Implementation step reads. Write your best guess and let it be corrected.
- **Name every project.** A project you leave off the `Projects:` line is a project nobody builds until the Verifier. `Projects: none` is for a change no project compiles.
- **Another repository is planned last.** A file there is named by absolute path, and `Projects:` names that repository's projects ([ADR-0028](../../docs/adr/0028-implement-claims-its-issue-and-pushes-only-what-lands.md)).

## The rules an Implementation step carries

Review judges every Implementation step's code by the repo's Coding standards and the Design principles. Copy the ones that bear on an Implementation step into its Implementation step file, so its Implementer has them in the one file it always reads before it writes.

- **Coding standards**: the files your prompt names. Read each the way you read code. Copy every rule that bears on the Implementation step's Footprint or on the kind of change it makes, such as a new test, a migration, or a public API, under the file's path. A rule you are unsure of goes in: a needless rule costs a few lines, and a missing one costs an Iteration.
- **Design principles**: `PRINCIPLES.md` at the path your prompt names. Copy each principle section that bears on the Implementation step by the same test, heading and text.

Copy word for word, with every `[judgement]` or `[hard]` marker kept: Review judges by the text, and a paraphrase is a different rule. Leave a section out when nothing applies, or when the repo has no Coding standards.
