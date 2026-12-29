# VISION.md Format

A Vision says what a project is for, who it is for, what it deliberately does not do, and which principles settle choices that keep coming back ([ADR-0092](../../docs/adr/0092-a-vision-answers-recurring-choices-for-the-project.md)). It speaks for the project, not for one person, and holds only lines the user explicitly agreed to. Every planning session reads it, so keep it short.

## Where it lives

- A repo with one context: `VISION.md` beside `CONTEXT.md` at the root.
- A repo with a `CONTEXT-MAP.md`: the root `VISION.md` holds what is true everywhere. A context gets its own `VISION.md` beside its `CONTEXT.md` once it has something of its own to say. That file holds its title and only what differs from the root file, and its line wins for that context.

A session reads the root file and those of the contexts it touches.

## Template

```md
# {Name of the project or context}: Vision

{One or two sentences on what the project is.}

**For**: {who it is for}

## What it does not do

- **{A rule.}** {One sentence with its reason or its limit.}

## Principles

- **{A rule.}** {One sentence with its reason or its limit.}
```

A list with no agreed entry is left out, heading included.

## The three tests

An entry in either list is proposed only when all three hold:

1. **It guides design choices.** You can name two different features where the line would decide what gets built or how it is designed.
2. **It takes a side.** Someone running a similar project could reasonably choose the opposite.
3. **It belongs to the project.** Another maintainer should follow it too, even if their own taste differs.

A glossary term, a coding rule, a single decision, and planned work each fail the first test. The opening and the `**For**:` line are not entries: the user agrees to them like any line, and the tests do not apply.
