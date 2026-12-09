---
name: code-review
description: Review changes since a commit, branch, or tag against the coding standards and the Spec. Use when the user wants a branch, a PR, or work in progress reviewed.
---

Two-axis review of the diff between `HEAD` and a fixed point the user supplies:

- **Standards** — does the code conform to this repo's documented coding standards?
- **Spec** — does the code faithfully implement the originating issue / PRD / spec?

Both axes run as **parallel sub-agents** so they don't pollute each other's context, then this skill aggregates their findings.

## Process

### 1. Pin the fixed point

**Re-review.** The review is a Re-review when all of these hold, and a full review otherwise:

- This conversation already holds a `/code-review` report for the current branch, with `reviewed up to` and a short SHA in its summary line. A report written for an agents-only caller, or before Re-reviews existed, has none.
- The user asks for a review again with no fixed point, or with the same fixed point as that report. Asking for the whole branch again ("review all of it again") or naming another fixed point is a full review.
- The caller hands no findings to check. Declined findings count as handed.

Whatever the user said is the fixed point — a commit SHA, branch name, tag, `main`, `HEAD~5`, etc. If they didn't specify one and this is not a Re-review, ask for it. A Re-review keeps the fixed point of the last report.

Capture the diff command once: `git diff <fixed-point>...HEAD` (three-dot, so the comparison is against the merge-base). Also note the list of commits via `git log <fixed-point>..HEAD --oneline`.

Before going further, confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the diff is non-empty. A bad ref or empty diff should fail here — not inside two parallel sub-agents.

Capture `git rev-parse --short HEAD` too: step 5 names it in the summary line.

A Re-review starts at `<last>`, the short SHA after `reviewed up to` in that report's summary line, and keeps the original fixed point for the Spec axis. When `git merge-base --is-ancestor <last> HEAD` fails, the commit is gone from the branch (a rebase, reset, or amend): review in full and open the report with one line saying so. Otherwise the Standards diff command and commit list run from `<last>` to `HEAD`: `git diff <last>...HEAD` and `git log <last>..HEAD --oneline`. The empty-diff check above stays on the whole change from the original fixed point. When `<last>..HEAD` holds no commits, step 4 sends no Standards reviewer.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. An Issue reference or a Spec path passed in. Inside an implement run the caller passes the path of the run's Spec copy, `.agents/runs/<slug>/spec.md`.
2. The Issue under discussion.
3. The Issue the run slug in the current branch's name points to, as the Tracker ref says.
4. If nothing is found, ask the user where the spec is. If they say there isn't one, the **Spec** sub-agent will skip and report "no spec available".

Issues live in the repo's **Tracker**: carry out each operation on one — file, read, list, rewrite, set status, comment, link, close — as `.agents/refs/tracker.md` says, or as [setup/LOCAL.md](../setup/LOCAL.md) says when the repo has no ref.

### 3. Identify the standards sources

Search the whole repo for every document whose purpose is to say how code should be written, judged from its name and headings. Check `.agents/refs/` first — the canonical spot for these. Always include `CODING_STANDARDS.md` and `CONTRIBUTING.md` when they exist.

On top of whatever the repo documents, the Standards axis always carries the **design principles** in [PRINCIPLES.md](PRINCIPLES.md) in this skill's directory, which apply even when a repo documents nothing. Two rules bind them:

- **The repo overrides.** A documented repo standard always wins; where it endorses something a principle would flag, suppress the finding.
- **A judgement call unless it names a defect.** Each principle is a labelled heuristic ("possible Boundary discipline breach"). Its finding is a hard violation only when it names a wrong result, a crash, or lost data — and, like any standard here, skip anything tooling already enforces.
- **A rule carries its weight.** A rule in a repo standard that starts with `[judgement]` is a judgement call when the diff breaks it. A rule that starts with `[hard]`, or with no marker, is a hard violation when the diff breaks it. A break that names a defect is a hard violation whatever the marker says ([ADR-0079](../../docs/adr/0079-a-coding-standards-rule-is-hard-unless-marked-judgement.md)).

### 4. Spawn the reviewers

Spawn the two axes in parallel as `skills:reviewer` (`agents/reviewer.md` at the plugin root), which is pinned to Opus at high effort ([ADR-0049](../../docs/adr/0049-agents-are-pinned-in-their-agent-files.md)). A caller that names another model and effort for the reviewers has them passed as `model` and `effort` on each Agent call, which override the pin. A caller that names **one axis** spawns only that axis's reviewer, and the report carries only that axis. A host without that agent type dispatches `general-purpose` with the same prompt.

Both briefs end with the same instruction, `<tw>` being the absolute path of [`technical-writing/SKILL.md`](../technical-writing/SKILL.md) (`/technical-writing` does not load as a skill): "Read `<tw>` and write your findings to its bar. Your entire report is one message." You present their reports nearly verbatim, so the plainness has to come from them. The parent keeps only the last message. A caller that says only agents read the report, as `/implement` does, gets briefs that end with "Your entire report is one message." alone: no person reads the report, so the bar protects no one. The Standards brief for that caller adds one closing line to the report (see the last bullet below); the Spec brief gets none.

**Standards sub-agent prompt** — include:

- The full diff command and commit list. On a Re-review they run from `<last>` (step 1).
- The list of standards-source files you found in step 3, and the absolute path of PRINCIPLES.md (in the folder the host loaded this skill from, confirmed with `ls` before you hand it over), with the instruction to list the headings of each first (`grep -n '^#'`) and read the sections that bear on the diff.
- The Spec's path from step 2, when a Spec was found, with the instruction to read its Implementation Decisions and Testing Decisions sections (`grep -n '^## '` finds them) before judging. A Judgement call that a decision there explicitly settles is dropped from the report. A Hard violation that a decision there explicitly mandates is reported as a Judgement call that names the decision.
- Findings the caller says were declined before, each with its reason, when the caller hands any: raise one again only when its reason does not hold, and say why.
- Findings the caller hands to check, when it hands any, as `/implement` does on a fixing Iteration: judge each as fixed or declined, and judge the fix itself against the standards. On a Re-review this skill hands over the Standards section of the last report as those findings: the reviewer reports each as `Fixed:` or `Still open:` in one line before any new findings, and raises new findings only on hunks in this diff.
- For a caller that says only agents read the report: the instruction that the report ends with one closing line, `Standards: <h> hard violations, <j> judgement calls`, counting the findings opened with `Hard violation:` and `Judgement call:` above it. A report with no findings still ends with it, reading zero of each. The caller matches that line to tell a complete report from a cut-off one.
- The brief: "Report — per file/hunk where relevant — (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any place the diff goes against a design principle: name the principle and quote the hunk. Open each finding with `Hard violation:` or `Judgement call:`. A hard violation breaks a rule a documented standard states, unless the rule starts with `[judgement]`, or names a defect — a wrong result, a crash, or lost data — whichever principle or rule it falls under. Every other finding, a break of a `[judgement]` rule included, is a judgement call, and a documented repo standard overrides a principle. Skip anything tooling enforces. Under 400 words."

**Spec sub-agent prompt** — include:

- The diff command and commit list, from the original fixed point even on a Re-review, because completeness is judged against the whole change.
- The path or fetched contents of the spec.
- On a Re-review, the Spec section of the last report, with the instruction to report each earlier finding as `Fixed:` or `Still open:` in one line before any new findings, and to repeat none of them in full. A requirement that is still missing stays `Still open:`.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding. Under 400 words."

If the spec is missing, skip the Spec sub-agent and note this in the final report.

On a Re-review with no commits since `<last>`, write the Standards section yourself: one line saying there were no new commits, then every earlier Standards finding as `Still open:`. The Spec sub-agent runs as usual.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned; a caller that named one axis gets only that heading. Do **not** merge or rerank findings — the two axes are deliberately separate (see _Why two axes_).

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any), then `reviewed up to <short sha>`, the `HEAD` captured in step 1. A caller that says only agents read the report gets no SHA. Don't pick a single winner across axes — that's the reranking the separation exists to prevent.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
