# ADR Format

An ADR states a decision in force and the reason it holds, as things stand today. It carries no history — git already keeps how the decision got here. Any ADR sitting in `docs/adr/` is in force; there is no status to check.

ADRs live in `docs/adr/` and use sequential numbering: `0001-slug.md`, `0002-slug.md`, etc.

Create the `docs/adr/` directory lazily — only when the first ADR is needed.

## Template

```md
# {Short title of the decision}

{1-3 sentences: what's the context, what did we decide, and why.}
```

That's it. An ADR can be a single paragraph. The value is in recording *that* a decision was made and *why* — not in filling out sections.

## Optional sections

Only include these when they add genuine value. Most ADRs won't need them.

- **Considered Options** — only when the rejected alternatives are worth remembering. An option once chosen and later dropped stays only as a rejected option with its reason, and only when someone might propose it again — drop it entirely when nobody is likely to.
- **Consequences** — only when non-obvious downstream effects need to be called out

## Rewriting an ADR in place

When a session changes a decision an ADR records, it rewrites that ADR in place, at Spec time, instead of adding a new one on top: same file, same number, updated to state the new decision. Rename the file when the title changes, and update every link to it across the repo in the same change.

When a decision is reversed with nothing put in its place, delete its ADR and remove every link to it.

## Numbering

Each `docs/adr/` folder keeps its own sequence, and every number in it belongs to one ADR for good: no two ADRs share a number, and a deleted or Folded ADR leaves a gap.

A new ADR takes one above the highest number its folder has ever held. Run `git fetch` first, then take the highest of:

- every ADR any branch has added or renamed into the folder: `git log --all --diff-filter=AR --name-only --format= -- <folder>`
- every file in the folder now, untracked ones included

Pick the number when you write the file, and pick it again just before the commit that adds the file — another session may have taken it in between. When it has, renumber the file and every link this session wrote to it. When the fetch fails, work from local history.

## When to offer an ADR

All four of these must be true:

1. **Hard to reverse** — the cost of changing your mind later is meaningful
2. **Surprising without context** — a future reader will look at the code and wonder "why on earth did they do it this way?"
3. **The result of a real trade-off** — there were genuine alternatives and you picked one for specific reasons
4. **Not predictable from the Vision** — a reader who knows the project's [Vision](./VISION-FORMAT.md) could not have predicted it. A decision that departs from a Vision line on purpose meets this.

If a decision is easy to reverse, skip it — you'll just reverse it. If it's not surprising, nobody will wonder why. If there was no real alternative, there's nothing to record beyond "we did the obvious thing." If the Vision predicts it, the reason is already written there.

### What qualifies

- **Architectural shape.** "We're using a monorepo." "The write model is event-sourced, the read model is projected into Postgres."
- **Integration patterns between contexts.** "Ordering and Billing communicate via domain events, not synchronous HTTP."
- **Technology choices that carry lock-in.** Database, message bus, auth provider, deployment target. Not every library — just the ones that would take a quarter to swap out.
- **Boundary and scope decisions.** "Customer data is owned by the Customer context; other contexts reference it by ID only." The explicit no-s are as valuable as the yes-s.
- **Deliberate deviations from the obvious path.** "We're using manual SQL instead of an ORM because X." Anything where a reasonable reader would assume the opposite. These stop the next engineer from "fixing" something that was deliberate.
- **Constraints not visible in the code.** "We can't use AWS because of compliance requirements." "Response times must be under 200ms because of the partner API contract."
- **Rejected alternatives when the rejection is non-obvious.** If you considered GraphQL and picked REST for subtle reasons, record it — otherwise someone will suggest GraphQL again in six months.
