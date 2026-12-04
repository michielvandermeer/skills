# A run lands on the branch it started from

`/implement` works against the **base branch**: the branch the original directory is on when the command starts, read again on a resume. When the Spec has a **Target repository**, that repository's checkout stands in for the original directory ([ADR-0028](0028-implement-claims-its-issue-and-pushes-only-what-lands.md)). The run branches from it, is reviewed and measured Green against it ([ADR-0029](0029-green-is-measured-against-the-base-branch.md)), and lands back on it. A run that left that branch would land the run's commits, and every commit the feature branch had over the default branch, on the default branch. A detached HEAD has no base branch, so the run halts.

## Considered Options

- **The repository's default branch, unless the prompt names another.** Rejected: the user already chose a branch by checking it out, and a run that leaves it surprises them.
- **Recording the base branch in the run folder at the start.** Rejected: the Spec copy would carry a field only the land reads. A resume reads the branch the user is on now, which is what they want it to land on.

## Consequences

- A fresh worktree is reset to the base branch, not rebased onto it: its branch has no commits of its own yet, and a host tool may have created it from another branch.
- `/maintenance-retro` judges a new check against the current branch.
