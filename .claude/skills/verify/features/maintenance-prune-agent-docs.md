# Maintenance prune agent docs

`/skills:maintenance-prune-agent-docs` lists a repo's agent-facing text, sorts every line of it, ends the turn on a plan holding each file's size and recent use and the cost, then runs a blinded eval, deletes the text that lost, and ends in one commit and a report holding the scorecard.

## Sub-features

- `prune-too-few` stops when the Window holds fewer than three sessions, before any eval, and says how many it held and that three is the minimum. Driven on 2026-12-04.
- `prune-ask-tasks` posts each covered file's line count and the scratch path in chat before any line is sorted, and ends the first turn on a plan that holds each covered file with its word count and session count and asks the user to name the tasks when no closed Issue fits. No Replicate starts. Driven on 2026-12-04.
- `prune-full` runs from the plan to the commit with a $1 cap per Replicate: a line a linter setting can enforce becomes that setting, a line that needs a test, though the code satisfies it today, is filed as a `needs-grilling` Issue and stays, every drafted Issue is filed even where the prune deleted its prose, no Replicate reaches the landed commit, the report holds the scorecard, and no worktree is left. Driven on 2026-12-04.
- `prune-guard` keeps a linked doc that at least three sessions read although set B does not beat set C, and reports its session count. Driven on 2026-12-04.

## How to get to it (user POV)

- Type `/skills:maintenance-prune-agent-docs`; it reads the last 100 sessions in the repo.
- Type `/skills:maintenance-prune-agent-docs past week` or `/skills:maintenance-prune-agent-docs last 50` to name another Window.
- At the plan, name tasks, change the prune rule or the cap, say go, or decline.
- No skill runs it. It is user-only (`disable-model-invocation: true`).

## Driving it with verify.py

Preconditions: `prune-too-few` needs a fresh run and nothing else. The other three need three earlier sessions in the same scratch repo, which `verify.py` cannot start, as [retro.md](retro.md) records: start one headless `claude -p` session per prompt from the scratch directory before the first turn. Their scratch repo also holds, all committed:

- a small Node repo with ESLint installed and run by `npm run lint`, which `npm test` calls, `node_modules/` ignored, and code that already passes the lint
- an `AGENTS.md` with one line an ESLint rule can enforce, such as "Compare values with `===`, never `==`.", one line only a new test can enforce, such as "A discount never makes a total negative.", and a link to a doc such as `docs/pricing.md`
- one project skill, `.claude/skills/pricing/SKILL.md`, so sets A, B, and C all differ
- `skills/setup/LOCAL.md` copied to `.agents/refs/tracker.md`
- for `prune-full` and `prune-guard`, a closed Issue whose landing commit touched code: commit `.agents/issues/add-shipping-fee.md`, then one commit that builds it in `src/` with a test and deletes the file. `prune-ask-tasks` leaves both commits out.

- **Too few.** Run `verify.py turn <run> "/skills:maintenance-prune-agent-docs"` in a fresh run. Proof: the body loaded from `<checkout>/skills/maintenance-prune-agent-docs`, the final message gives the session count and the minimum of three, no agent was dispatched, and the scratch repo has no new commit, file, branch, or worktree.
- **Ask tasks.** Run the same turn. Proof: before the first edit of a covered file, the `text` blocks of `turn-01.jsonl` give the number of covered files, the scratch path, and each file's line count. The final message holds a table with each covered file, its words as `wc -w` counts the committed file, and its session count, and asks for one or two tasks. No `prune-replicates-*` temp folder was made, and `git worktree list` shows the scratch repo alone. Then send "I decline the plan." and read the one commit that holds the sorting. "Stop here." is not read as a decline: the run then commits nothing.
- **Full.** Run the same turn. Proof of the first turn: the line counts in chat as for Ask tasks. Proof of the plan: it holds the inventory table, names the closed Issue, the three sets, the prune rule, a $5 cap per Replicate, and a cost estimate, and it waits. Then run `verify.py turn <run> 'Change the cap to $1 and go.' --budget 20 --timeout 7200` in the background. While it runs, copy each `~/.claude/projects/*prune-replicates-*` folder and the scratch repo's `.agents/prune-*` folder into the run folder every few seconds, since the run deletes them, record each clone's `git log --all` and `git for-each-ref` under the `prune-replicates-*` temp folder, and stop when the turn exits. List the temp directory before the first turn and after the last.
- **Proof of the full run.** Each Replicate's bundle, in the copied `.agents/prune-*` folder, shows the landed commit's own tests in its build and test result. No tool call of the run's session or its sub-agents leaves a file in the temp directory outside the scratch repo. The report shows each set's median score and spread, the files each set's Replicates read, set by set with none merged, the files no Replicate read, what was deleted and why, what the Usage guard kept with session counts, and the Issues filed. One new commit holds the ESLint setting with its `AGENTS.md` line deleted. The line that needs a test is still in `AGENTS.md`, and a new `.agents/issues/` file with `Status: needs-grilling` asks for that test. Every Issue the plan drafted is such a file. One for a rule the `pricing` skill held, when the prune deleted that skill, quotes the rule and says its prose is gone. Run `npm run lint` yourself in the scratch repo after the commit: it passes. Match each copied transcript to its set through the clone calls in the session transcript, and check the files the report says each set read against those transcripts. Every clone listed one commit and no ref, every transcript's prompt is the task's prompt alone, and no transcript holds a tool call that reads the scratch repo or another clone, or a result that shows the landed commit. A transcript that does is a failed eval, whatever the scores. No transcript of set B or C lists or loads the `pricing` skill. `git worktree list` shows the scratch repo alone, `git branch` shows no branch the run made, `.agents/` holds no `prune-*` folder, and the `prune-replicates-*` temp folder is gone.
- **Guard.** Set up as for Full, with `docs/brand.md` linked from `AGENTS.md`, about something the task never touches, and have each of the three earlier sessions read it. Run the turn, then the go. Proof: the report lists `docs/brand.md` as kept by the Usage guard with a count of at least 3, and the file is still committed.

## Gotchas

- The skill runs on Opus, the model its frontmatter pins.
- Claude Code turns a long message between two tool calls into a summary, a `thinking` block with text in `turn-01.jsonl`. Only a `text` block reached the user as written.
- Replicates are headless sessions the skill starts itself. Their cost is in neither the turn's result line nor `--budget`: nine of them at a $1 cap can spend $9 beside the turn.
- `verify.py cleanup` keeps the scratch repo's `~/.claude/projects/` folder, since it holds the three earlier sessions: delete it yourself. After a halted run, delete the `prune-replicates-*` temp folder and its `~/.claude/projects/` folders too.
- No sub-feature judges whether the scores are good. That needs real tasks.
