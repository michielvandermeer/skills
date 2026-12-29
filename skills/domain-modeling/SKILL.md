---
name: domain-modeling
description: Build and sharpen a project's domain model, its glossary, ADRs, and Vision. A Library skill other skills read by path.
disable-model-invocation: true
user-invocable: false
---

# Domain Modeling

Actively build and sharpen the project's domain model as you design. This is the *active* discipline — challenging terms, inventing edge-case scenarios, and writing the glossary, decisions, and Vision lines down the moment they crystallise. (Merely *reading* `CONTEXT.md` for vocabulary is not this skill — that's a one-line habit any skill can do. This skill is for when you're changing the model, not just consuming it.)

## File structure

Most repos have a single context:

```
/
├── CONTEXT.md
├── VISION.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

If a `CONTEXT-MAP.md` exists at the root, the repo has multiple contexts. The map points to where each one lives:

```
/
├── CONTEXT-MAP.md
├── VISION.md                         ← true everywhere
├── docs/
│   └── adr/                          ← system-wide decisions
├── src/
│   ├── ordering/
│   │   ├── CONTEXT.md
│   │   ├── VISION.md                 ← only with lines of its own
│   │   └── docs/adr/                 ← context-specific decisions
│   └── billing/
│       ├── CONTEXT.md
│       └── docs/adr/
```

Create files lazily — only when you have something to write. If no `CONTEXT.md` exists, create one when the first term is resolved. If no `docs/adr/` exists, create it when the first ADR is needed. `VISION.md` is the exception: [Keep the Vision current](#keep-the-vision-current) says who creates it.

## During the session

### Challenge against the glossary

When the user uses a term that conflicts with the existing language in `CONTEXT.md`, call it out immediately. "Your glossary defines 'cancellation' as X, but you seem to mean Y — which is it?"

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account' — do you mean the Customer or the User? Those are different things."

### Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible — which is right?"

### Update CONTEXT.md inline

When a term is resolved, update `CONTEXT.md` right there. Don't batch these up — capture them as they happen. In a round-based session the term resolves when the user's answer arrives, or when a declaration has stood through the round it appeared in; the entry is written before the next round goes out, and a declaration promising an entry later is the batching this rule forbids. Use the format in [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md).

`CONTEXT.md` is a glossary and nothing else: an intro and `## Language` entries. It is no spec, scratch pad, or home for implementation decisions. Before writing an entry, apply the Rules in [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md#rules): an entry defines what a term is, never how the application uses it or is built. A rule, usage, or implementation fact that surfaces goes in the code, or in an ADR when the code cannot explain it and the four ADR conditions below hold.

### Keep the Vision current

This applies only where a `VISION.md` exists, at the root or in a context. Only `/vision` creates the first one, so a project without one gets no proposed lines. Once the root file exists, you may create a context's own file for a line that holds only there. [VISION-FORMAT.md](./VISION-FORMAT.md) says where the files live, what they look like, and the three tests an entry must pass.

Later sessions answer questions from the Vision, so it takes only what the user explicitly agreed to. Each case below is its own question at every altitude, never a declaration, because silence would accept a declaration:

- **A new principle.** An answer shows a principle that passes the tests and that no line states yet. Ask "Should the Vision say this?", with the proposed line and two features it would decide. The one exception is a new line that `/vision` shows in a numbered draft: the draft is a question that needs an answer, so silence still accepts no line.
- **An answer, or an objection to a declaration, that goes against a line.** Ask whether this is an exception or the line should change. An exception leaves the line as it is.

In a repo with a `CONTEXT-MAP.md`, the question names the file the line is in or would go in. Add, change, or drop a line only after an explicit yes, and save the file before the next round goes out.

Answers that speak of the person in the third person, or that pass on standing instructions on their behalf, come from another agent, which cannot agree for the person. Leave the Vision as it is, and name each candidate line in the closing message.

### Offer ADRs sparingly

Only offer to create an ADR — in a round-based session, as a declaration the user can decline — when all four are true:

1. **Hard to reverse** — the cost of changing your mind later is meaningful
2. **Surprising without context** — a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off** — there were genuine alternatives and you picked one for specific reasons
4. **Not predictable from the Vision** — a reader who knows the project's Vision could not have predicted it. A decision that departs from a Vision line on purpose meets this.

If any of the four is missing, skip the ADR. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md).

When the decision on the table already has an ADR, follow [Rewriting an ADR in place](./ADR-FORMAT.md#rewriting-an-adr-in-place).

An ADR argues, and a glossary entry defines. For the argument, read [`technical-writing/SKILL.md`](../technical-writing/SKILL.md) and follow it — `/technical-writing` does not load as a skill. Where either document fixes the meaning of a term, spend whatever words precision needs on what the term means, never on how it is used — that is a definition site, and it is the one place plainness gives way.
