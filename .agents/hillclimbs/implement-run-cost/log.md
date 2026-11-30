# List-price cost of an /implement run on the Recorded runs (USD per run, summed over both Recorded runs, lower is better)

Measured by `measure.py`: Replays of the Verifier and Reviewer dispatches of the Recorded runs `spec-1828` (median shape) and `spec-1903` (90th percentile) under a skills checkout, every other dispatch at its recorded cost (ADR-0086); a change outside `agents/verifier.md` and `agents/reviewer.md` reruns both Specs in full.

## Ideas not yet tried

- Verifier or Reviewer on a cheaper model or lower effort (Issue idea 3) — **not reachable through the agent file**: both Recorded runs, and most real mvdmio-suite dispatches (≈320 of ≈380 Verifier and Reviewer calls counted 2026-11-29), pass `model: sonnet, effort: high` on the Agent call, which overrides the front matter. It needs the `/implement` text to change what the main session passes, which reruns both Specs in full (~$70 a measurement): not affordable under this Hillclimb's spend limit.
- Fewer, larger Steps or more, smaller ones (Issue idea 4) — Planner change, full rerun: not affordable under this spend limit.

## Hillclimb 2026-11-29

Started from: #80. Target: 30% below the baseline. Minimum Attempts: 10. Deadline: none. Spend limit: $300 list price in all, of which ~$75 is held back for the final check (both Specs in full, 3 runs per side), so Attempts stop at $225.
Spent: $171.24 — rewritten after each measurement.
Baseline: $13.68 ($13.32–$14.28, 3 runs), work 21 Replays, errors 5. Split: main $2.34, implementer $2.41, planner $1.41 (all at recorded cost), verifier $6.31, reviewer $1.22 (replayed). Already failing (guard): spec-1903 Reviewer dispatch 3 misses its recorded "Hard violation … `!`" finding in 3 of 3 Replays; the spec-1828 Verifier (dispatch 4) reports `failed` on a real test gap in 1 of 3. The guard is judged dispatch by dispatch against these. No weekly-limit share: the status line does not run under `claude -p` (0 values written), so the share-to-dollars ratio #80 asks for cannot be stated; the cap is in list-price dollars only.
Harness fix before the baseline (`dc4eba8`): the first baseline attempt showed the Replay worktree at the wrong path with no `bench-run` branch, seeded Replays that blocked in seconds yet passed, and Reviewer Replays on Opus where the recorded call passed Sonnet. Fixed and the baseline measured again; the first attempt's $10.99 and a $1.56 smoke Replay are in the total.
Sensitivity check: a Reviewer told to read every `.agents/refs/` and `.agents/skills/` file in full and `git log -15 -p`, Reviewer Replays only, 3 runs per side: $12.07 ($12.01–$12.17) against $23.33 ($23.02–$24.11) — separated. It cost $41, more than planned.
Tests: `python3 -B benchmark/test_benchmark.py`, 226 tests, all pass. Already failing: none.
Result: — written in step 7.

| # | Idea | Change | Before | After | Tests | Verdict | Note |
|---|------|--------|--------|-------|-------|---------|------|
| 1 | Verifier bundle: app lifecycle batched (one blocking start-and-wait per app, one scratch script per app for all its Hand checks with a pass/fail line each, one DB create/drop, teardown once), Verify skill and refs read by heading for driven apps only, driver scripts by `--help`, diff read as `--stat` then per-file | `agents/verifier.md` steps 1 and 3 | $13.17 ($13.10–$13.23) | $11.39 ($11.07–$12.66) | 226 pass | kept | Verifier Replays only, 24 Replays alternating, 3 runs per side. Verifier $6.06 → $4.28 (−29%); seeded Replays caught the break 6 of 6 on both sides, cheaper after (spec-1903 seeded $2.0–$2.8 against $4.6–$6.1). Guard failures 4 before, 3 after: the spec-1828 Verifier reported `failed` on the same real test gap in 6 of 6 Replays on both sides (1 of 3 at the baseline); spec-1903 dispatch 6 `failed` once, before side. After-side reports still ran every Hand check and the suite. Measurement cost $64.69. |
| 2 | Reviewer reads by part: diff `--stat` then per file, long refs by heading then the sections the diff's constructs touch, grep the refs for those constructs first | `agents/reviewer.md`, one paragraph | $11.96 ($11.94–$12.03) | $12.08 ($11.96–$12.23) | 226 pass | reverted | Reviewer Replays only, 18 alternating, 3 runs per side. Ranges overlap: no change (Reviewer $1.01 → $1.13). Guard worse: spec-1903 dispatch 3 failed 3 of 3 after against 2 of 3 before, and after missed its "Judgement call" finding twice, which before never did. The Reviewer is small ($0.15–$0.71 a dispatch); the recorded 109k characters read did not turn into cost the instruction could remove. Measurement cost $6.92. |
