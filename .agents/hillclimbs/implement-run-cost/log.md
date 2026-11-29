# List-price cost of an /implement run on the Recorded runs (USD per run, summed over both Recorded runs, lower is better)

Measured by `measure.py`: Replays of the Verifier and Reviewer dispatches of the Recorded runs `spec-1828` (median shape) and `spec-1903` (90th percentile) under a skills checkout, every other dispatch at its recorded cost (ADR-0086); a change outside `agents/verifier.md` and `agents/reviewer.md` reruns both Specs in full.

## Ideas not yet tried

- Batch the Verifier's app lifecycle (`agents/verifier.md` step 3 and the foreground/background bullet) — one command per app that starts and waits with a timeout, no Reads of task output to poll, one scripted browser pass per Hand check, teardown once at the end. About 36 of spec-1903's 63 Verifier turns are app lifecycle (~$1.8). Expected −$1.2.
- Verifier read discipline — read the target's Verify skill and feature file only for apps a Hand check drives; refs by heading, then the needed sections; no whole-file `cat` of `verify-browser.mjs`. spec-1903 read ~100k characters of skill and ref files. Expected −$0.2 to −$0.4.
- Verifier diff reads — `git diff --stat` first, then per-file diffs for the paths the Spec names, in place of the whole diff (spec-1903: 37k characters). Expected −$0.1 to −$0.2.
- Reviewer reads refs and skills by section (`agents/reviewer.md`) — the 1828 Reviewer read 109k characters in 7 turns. Expected −$0.2 to −$0.3; risk: spec-1903 dispatch 3's two recorded findings.
- Verifier or Reviewer on a cheaper model or lower effort (Issue idea 3) — **not reachable through the agent file**: both Recorded runs, and most real mvdmio-suite dispatches (≈320 of ≈380 Verifier and Reviewer calls counted 2026-11-29), pass `model: sonnet, effort: high` on the Agent call, which overrides the front matter. It needs the `/implement` text to change what the main session passes, which reruns both Specs in full (~$70 a measurement): not affordable under this Hillclimb's spend limit.
- Fewer, larger Steps or more, smaller ones (Issue idea 4) — Planner change, full rerun: not affordable under this spend limit.

## Hillclimb 2026-11-29

Started from: #80. Target: 30% below the baseline. Minimum Attempts: 10. Deadline: none. Spend limit: $300 list price in all, of which ~$75 is held back for the final check (both Specs in full, 3 runs per side), so Attempts stop at $225.
Spent: $99.63 — rewritten after each measurement.
Baseline: $13.68 ($13.32–$14.28, 3 runs), work 21 Replays, errors 5. Split: main $2.34, implementer $2.41, planner $1.41 (all at recorded cost), verifier $6.31, reviewer $1.22 (replayed). Already failing (guard): spec-1903 Reviewer dispatch 3 misses its recorded "Hard violation … `!`" finding in 3 of 3 Replays; the spec-1828 Verifier (dispatch 4) reports `failed` on a real test gap in 1 of 3. The guard is judged dispatch by dispatch against these. No weekly-limit share: the status line does not run under `claude -p` (0 values written), so the share-to-dollars ratio #80 asks for cannot be stated; the cap is in list-price dollars only.
Harness fix before the baseline (`dc4eba8`): the first baseline attempt showed the Replay worktree at the wrong path with no `bench-run` branch, seeded Replays that blocked in seconds yet passed, and Reviewer Replays on Opus where the recorded call passed Sonnet. Fixed and the baseline measured again; the first attempt's $10.99 and a $1.56 smoke Replay are in the total.
Sensitivity check: a Reviewer told to read every `.agents/refs/` and `.agents/skills/` file in full and `git log -15 -p`, Reviewer Replays only, 3 runs per side: $12.07 ($12.01–$12.17) against $23.33 ($23.02–$24.11) — separated. It cost $41, more than planned.
Tests: `python3 -B benchmark/test_benchmark.py`, 226 tests, all pass. Already failing: none.
Result: — written in step 7.

| # | Idea | Change | Before | After | Tests | Verdict | Note |
|---|------|--------|--------|-------|-------|---------|------|
