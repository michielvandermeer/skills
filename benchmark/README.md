# Skills benchmark

Measures what a change to these skills costs or saves in an `/implement` run, in tokens and in quality. It runs `/implement` headless on a few frozen Specs, once per run on a baseline skills commit and once on a candidate, then compares them.

**Use it only for a skills change meant to cut cost** (fewer tokens, fewer agents, a cheaper model or effort). It is the check on that claim. A change meant to alter behaviour needs a review, not a benchmark.

## Cost warning

A full pass is **specs x runs x 2** real `/implement` runs. With the four Specs and five runs per side that is 40 runs. `ref/token-analysis.md` puts a run at about $20 to $30 of list-price tokens, so a pass is about **$800 to $1,200** API-equivalent and many hours. Read the dollars as relative weight, not money (see that file's caveats). To spend less, run `--specs` with one or two ids, but a verdict needs enough valid runs. On a single Spec the smallest possible rank-sum p is 0.029 with 4 valid runs per side and 0.1 with 3, so fewer than 4 can never leave "inconclusive". The runner prints this arithmetic and runs nothing until you add `--yes`.

## How to run

You need `claude` (logged in), `git`, `gh` (reads only), `dotnet`, `bun`, and Docker for the integration tests the scorer runs. Python 3 only, standard library; PyYAML is used when present.

1. **Both commits carry benchmark mode.** The baseline is a commit that has [benchmark mode](../docs/adr/0066-a-benchmark-run-writes-nothing-outside-its-checkout.md); the candidate is that commit plus your change, committed locally. The runner refuses a commit without `SKILLS_BENCHMARK` in `skills/implement/SKILL.md`. Nothing is pushed: the runner loads each commit as a plugin with `--plugin-dir`, not the installed plugin.
2. **Write the claim** in the words you would ship, such as "Pinning the Verifier to Haiku cuts the cost of an /implement run by 5% or more with the same quality."
3. **Plan, then run:**
   ```
   python benchmark/run.py --baseline <ref> --candidate <ref> --model sonnet --effort high \
       --claim "<the claim>" --runs 5          # prints the plan
   python benchmark/run.py ... --yes           # runs it
   ```
   `--model` and `--effort` are required and apply to both sides. Run one Spec once first (`--specs ui-bug-394 --runs 1 --yes`) and read `benchmark/runs/<run id>/`: `stream.jsonl` (the init event names the plugin path), `bench.log` (the `NOOP` lines), `transcripts/`, `score.json`.
4. **Compare:** `python benchmark/compare.py <baseline sha> <candidate sha>`. It prints the report and saves it to `benchmark/results/compare-<a>-<b>.md`. The exit code is 2 when the verdict is inconclusive.
5. **Test the tooling** (synthetic transcripts, a fake `claude`, no model): `python benchmark/test_benchmark.py`.

Runs go in order baseline, candidate, baseline, candidate, one at a time, Spec by Spec within each repeat. `benchmark/results/<sha12>.csv` holds one row per run of that skills commit and is rebuilt from `benchmark/runs/` after every run. Commit the CSVs and the report; `runs/` and `work/` are ignored.

## What a run does

Per run: a throwaway worktree of the target repo at the Spec's base, on its own branch (so `/implement` lands there and nowhere else), then `claude -p '/implement #N'` with `--plugin-dir` set to a worktree of the skills commit, every other plugin the user or the target repo enables turned off with `--settings`, `--permission-mode bypassPermissions`, and a fixed `--model` and `--effort`. The scorer then builds and tests the result, and the runner deletes the worktree and every branch.

It writes nothing outside the checkout, in layers:

| Outward write | In the skill | Guard |
|---|---|---|
| Claim of the Issue (step 1, `gh issue edit --add-assignee`) | benchmark mode runs `bench-log` instead | `gh` shim refuses writes; `Bash(gh issue edit *)` denied |
| Push (step 5) | benchmark mode runs `bench-log` instead | `pre-push` hook, `pushurl` set to nothing, `Bash(git push *)` denied |
| Comment, close, label, PR, release | no step does them | `gh` shim, tool deny rules |
| Production Postgres and Stripe MCP servers (the target's `.mcp.json`) | no step uses them | `--strict-mcp-config` with an empty config, or with only the servers the Spec's `mcp_servers` names |
| Agents | none of `planner`, `implementer`, `reviewer`, `verifier` holds a write, so none is edited; the skill adds one line to every sub-agent prompt | the same guards |

Every run's `--settings` also carries a status line command (`usage_share.py`) that appends the weekly-limit value to `usage.log` in the run's folder.

**Recording.** `python benchmark/run.py --record <spec-id> [--skills <ref>] [--model sonnet] [--effort high]` makes a **Recorded run**: one run of one Spec on the skills checkout's HEAD, with no `--yes`. It goes through the same runner, guards and scorer, and refuses a run the scorer finds invalid. Its `--settings` gains a hook before every Agent call (`record.py`) that keeps the dispatch's agent, prompt and start commit, and a ref `refs/recorded/<run id>/<n>` in the target clone, which the worktree and branch cleanup leaves alone, as it does `refs/recorded/<run id>/landed`. `benchmark/work/recorded/<run id>/` then holds `recorded.json` (each dispatch's role, agent, prompt, start commit, cost by token kind and model, and verdict, and the main session's cost) and the transcripts. Recording also seeds a broken Verify dispatch (`seed.py`): the landing diff's non-test hunks (bookkeeping paths left out) are reverted one at a time on the landed commit in a throwaway worktree, the Spec's `tests` run there, and the first hunk whose revert fails a test the run added (its name is in the landing diff's added test lines) is kept as the seeded commit under `refs/recorded/<run id>/seeded`. `recorded.json` carries it as `seeded_dispatch`, beside the `dispatches` list: the last Verify dispatch's prompt and agent, the seeded commit, `seeded`, the hunk and the failing test, and no cost or verdict. A run with no qualifying hunk, or with no Verify dispatch, is refused, and its folder and `refs/recorded/<run id>/` refs are removed.

**Replay.** `python benchmark/replay.py <recorded-run> <dispatch> --skills <checkout>` reruns one dispatch of a Recorded run under the skills in `<checkout>`, which may hold uncommitted changes. `<recorded-run>` is a run id under `benchmark/work/recorded/` or the path of its folder; `<dispatch>` is a dispatch's number in `recorded.json` or `seeded`. It adds a detached worktree of the target clone at the dispatch's start commit (a leftover one from a crashed Replay is cleared first), at the path the prompt names (`<clone>/.claude/worktrees/<slug>`, compared by resolved path; `work/replay-w` when the prompt names none inside the clone), and creates the branch `run.BASE_BRANCH` (`bench-run`) at the Recorded run's base, because prompts name it as base; the clean-up removes both. For `seeded` the worktree is built on the start commit of the Verify dispatch the seeded one copies, with `seeded_dispatch.hunk.patch` reverse-applied and folded into a new commit with that start commit's parent, message, author and committer (nothing in `git log` says "seeded"); a patch that does not apply refuses the Replay before it spends anything. It runs `claude -p` there with the recorded prompt, `--agent` set to the dispatch's agent (`skills:verifier`), and `--plugin-dir <checkout>`, under every guard a full run has. `--model` and `--effort` are the ones the Recorded run's main session passed on the dispatch's `Agent` call (found by its prompt in `transcripts/<session>.jsonl`; they override the agent file), else the front matter of `<checkout>/agents/<role>.md`, because the Claude Code docs do not say that an agent file's effort applies when the agent is the session's main thread; a value neither gives refuses the Replay before it spends anything. `result.json` records `model_source` and `effort_source` (`call` or `agent file`). Its folder is `benchmark/runs/<replay id>/`, with a `result.json`.
- **Passes** when its last report's `status:` equals the recorded one and every recorded finding is raised; extra findings do not fail it. A **judge** (`judge.py`), a headless `claude -p` call on Sonnet at medium effort, answers one yes-or-no line per recorded finding; it runs only when the status matches and there are recorded findings, and a reply without one line per finding fails the Replay. A Replay of the seeded dispatch passes when its status is `failed` or `stopped` and at least one finding is a real one (a line starting with `none` is not), and calls no judge; `blocked` fails it.
- **Output**: one line with the Replay's list-price cost beside the recorded cost, the judge's cost apart (it counts toward the spend total, not the Replay's cost), the weekly-limit values the status line wrote and their share, and the agent the init event names. Exit code 0 passed, 1 failed, 2 could not run.

Every refusal is logged to `bench.log` as `BLOCKED`, and the scorer counts them: a run that tripped a guard did not follow benchmark mode. The `gh` shim lets read commands through (`issue view`, `api` without a write method or fields, `search`) so the run can read its Issue.

## What it measures

- **Tokens and cost** (`metrics.py`): input, cache-write (5-minute and 1-hour), cache-read and output tokens from the main transcript and every subagent transcript, deduplicated by message id and request id, split by model and by role (main session, `planner`, `implementer`, `reviewer`, `verifier`; any other agent counts as `other`), with the subagent count, wall time, largest context and cost at list prices. A model it has no price for is priced as Sonnet and flagged.
- **Quality** (`score.py`): the Spec's build and tests pass (`specs.yaml` lists the commands); the Verifier's last report says `status: passed` (`skipped` when no Verifier ran); the diff size against the real landing commit; tests that assert exact markup (tags, class names, attributes) or exact content text, found by a pattern scan of the added test lines, which is a heuristic and lists its hits in `score.json`; errors, guard trips and failed runs.
- **Did the work happen?** A run is **invalid** when it timed out or claude failed, no commit landed, no subagent ran, no test command appears in the transcript, the Spec's tests ran no tests, or the skills under test were not the plugin that loaded. Invalid runs are counted in the report and left out of every median.

## The verdict

The report states the claim, then one of **cheaper**, **costlier**, **no measurable difference** or **inconclusive**.

- The number is list-price cost per run, pooled over the Specs relative to each Spec's baseline median, with the sum of per-Spec medians as dollars for one pass. Tables give median and range per side for cost, tokens, subagents, wall time and largest context.
- A gap no bigger than the run-to-run spread (the larger range of the two sides) is **no measurable difference**. A bigger gap needs an exact rank-sum p below 0.05, else **inconclusive**.
- **Inconclusive** also when the two sides' build and tests were not scored, the Issue changed between runs (its hash is recorded), or no Spec has a valid run on both sides. Mismatched model or effort is refused with no table.
- The limiter is the role that dominates cost. A saving bigger than that role's share is called out as probably measuring something else.
- Quality regressions are listed under the verdict: build, tests or the Verifier passing less often, more tests asserting markup or text, more invalid runs, more API errors, a median diff size outside 0.67 to 1.5 times the baseline's.

## Mapping to the benchmark checklist

| Checklist | Here |
|---|---|
| Write the claim first | `--claim` is required; the report prints it first |
| Read what the script times | tokens and cost come from transcripts; wall time is reported but is machine-dependent |
| Machine load | sides alternate A,B,A,B; the report says whether they did; `load` is in `meta.json` where the OS gives it |
| 1. Why not double? | the Limiter line names the role and its share |
| 2. Was it tuned? | one `--model`/`--effort` for both sides, the plugin loaded from the checkout under test and verified from the init event, mismatches refused |
| 3. Did it break limits? | the saving is checked against the dominant role's share |
| 4. Did it error? | API errors, tool errors, failed runs, guard trips, build, tests, Verifier, counted per side |
| 5. Does it reproduce? | `--runs 5` alternating, median and range, exact rank-sum test |
| 6. Does it matter? | cost of a whole pass over the Specs, and each role's share |
| 7. Did it even happen? | landed commit, tests that ran, subagents; invalid runs flagged and excluded |
| Report | verdict first, number with unit, runs and range, limiter; inconclusive when 4 or 7 could not be checked or settings differ |

## Known limits

- Built and tested without a real `/implement` session. The first real run decides whether the transcript layout, the `stream-json` init event and `claude -p '/implement #N'` behave as assumed; a run where the skill did not start shows up as invalid (no subagent ran).
- The target Issues are live. A changed Issue body is detected, an added comment is not.
- `tests_ok` is strict: a test that also fails on the base counts against the run, on both sides alike.
- Browser pass only where a Spec asks for it: a Spec's `mcp_servers` names the servers of the target's `.mcp.json` its Verify skill needs, and a run of that Spec loads those and no others. With none named, the Playwright MCP is off on both sides.
- The weekly-limit share is an upper bound: it is the last `rate_limits.seven_day.used_percentage` a run's status line saw minus the first, and other sessions on the account move that figure too. Whether `claude -p` runs the status line command has not been seen yet.
- Your own `~/.claude` settings and other installed plugins are part of the configuration; keep them the same for both sides.
- Paths in a Windows worktree run long; the runner sets `core.longpaths`.

## Files

`specs.yaml` the frozen Specs (base is the landing commit's parent) - `run.py` the runner - `guards.py` the `gh` shim, `pre-push` hook and `bench-log` - `metrics.py` transcript extractor - `recount.py` Implementer-session counts from the Claude Code logs, before and after a skills commit (no argument) or the #56 triage selection (`--triage`) - `recount_compaction.py` /implement run and Implementer counts (peak context, cost, Iterations by Implementation steps group, how runs end, findings, reverted landings) from the Claude Code logs, for the #61 compaction pilot; a before, after and mixed column, the second baseline, the after window's compactions, their measured saving, the compaction group against the control group, the Reviewer model split, the verdict (keep the window or reopen it, with the conditions that held and the raw counts) and the noise list (no argument), and the recovered baseline selection with its second baseline (`--baseline`) - `compaction_logs.py` the log reader behind `recount_compaction.py` (runs, turns, compactions, landings) - `recount_startup.py` sub-agent startup counts (first request, skills listing, tools, cost, findings, send-backs, lost-tool attempts) before and after a skills commit, then a verdict and a noise list (no argument) or the original #62 selection (`--baseline`) - `recount_grilling.py` grilling-session counts from the Claude Code logs, to compare with the figures in ADR-0027: the Explorers' median share of a session's tokens (by largest context and by summed tokens), the sessions with a Round while an Explorer ran, and the sessions where the main session read a file that is not Markdown (`--since`, log roots) - `pick_specs.py` the two mvdmio-suite Specs to record, from the real session logs: a line per landed run (Implementation steps, Iterations as the run's Verifier dispatches, test runs, browser commands), the median and 90th-percentile shape, and the run nearest each with the commit it started from, as `specs.yaml` entries (`--root`, `--since`) - `record.py` the dispatch hook and the `recorded.json` writer for `run.py --record` - `seed.py` the seeded Verify dispatch: the landing diff's hunks, one reverted, the Spec's tests run on it - `replay.py` reruns one dispatch of a Recorded run under a skills checkout and reports its cost and verdict - `judge.py` the Sonnet judge that compares a Replay's findings with the recorded ones, and the pass rule - `usage_share.py` the status line command and the weekly-limit share reader - `.agents/hillclimbs/implement-run-cost/measure.py` the frozen measure script of the #80 Hillclimb: it picks Replay, rerun or nothing from the files that differ between two skills checkouts, measures the Recorded runs, and prints one line per side (`--plan` prints the path and spends nothing) - `plugin_windows.py` the plugin-cache-SHA windowing both recount scripts share - `score.py` quality scoring - `collect.py` CSV rows - `compare.py` the report - `test_benchmark.py` and `fixtures/` the tests.
