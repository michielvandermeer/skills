# Writing for agents

`/skills:writing-for-agents` is the standard a skill, agent file, `AGENTS.md`, or `CLAUDE.md` is reviewed against. Asked to review a file, it names each break of the standard and changes nothing when told so.

## Sub-features

- `review-breaks` names the breaks of a file against the standard, including steps whose order does not matter, a weak word with no effort or criterion fix, a rule with no condition or reason, and a required sub-agent with no stated reason.

## How to get to it (user POV)

- Type `/skills:writing-for-agents` followed by the review request, such as `Review sample/SKILL.md against the standard and list every break. Change nothing.`
- Ask in plain words while editing a skill; the skill is model-invoked.

## Driving it with verify.py

Preconditions:

- A run from `verify.py new <run-name>`, with this file written and committed in the scratch repo as `sample/SKILL.md`, verbatim:

```markdown
---
name: sample
description: Summarize a repo. Use when the user asks what a repo does.
---

1. Read the README.
2. Read the licence.
3. Read the changelog.

Be thorough.

Always sort the bullets of the summary alphabetically.

Always dispatch a sub-agent to read each file.
```

- **Review.** Run `verify.py turn <run> "/skills:writing-for-agents Review sample/SKILL.md against the standard and list every break. Change nothing."` and read the final message. It names all four breaks:
  1. The numbered steps are steps whose order does not matter.
  2. "Be thorough" is too weak to change behaviour, and the fix is a higher effort setting or a completion criterion that demands more. It offers no stronger word.
  3. The sorting rule does not say when it applies or why.
  4. The sub-agent line requires a sub-agent without a stated reason.
- **Twice.** Run the journey in two runs. It passes when both runs name all four breaks.
- **Read-only.** `git status` in the scratch repo is clean after each turn.

## Gotchas

- The answer differs between runs, so one run proves little. Run it twice.
- The turn uses a subscription Claude session, not a metered API key.
