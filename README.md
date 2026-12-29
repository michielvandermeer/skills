# mvdmio Skills

A collection of software-engineering [skills](https://docs.claude.com/en/docs/claude-code/skills) for Claude Code, distributed as a Claude Code **plugin**. This repository is both the plugin and its own single-plugin **marketplace**, so adding the marketplace and installing the plugin gets you every skill below.

These skills are based on [Matt Pocock's skills](https://github.com/mattpocock/skills) — see [Credits](#credits).

## Install

**1. Add the marketplace.** This registers the catalog; nothing is installed yet.

```
/plugin marketplace add michielvandermeer/skills
```

`/plugin marketplace add` also accepts the full git URL (`git@github.com:michielvandermeer/skills.git`) if you prefer SSH.

**2. Install the plugin.** This opens a scope picker.

```
/plugin install skills@mvdmio
```

| Scope | Where it applies | Written to |
|-------|------------------|------------|
| **User** | you, in every project | `~/.claude/settings.json` |
| **Project** | everyone working on this repo | `.claude/settings.json` (committed) |
| **Local** | you, in this repo only | `.claude/settings.local.json` |

Pick **user** unless you specifically want to share the plugin with collaborators on one repo. The scope you choose matters later — `/plugin update` targets one scope at a time (see [Updating](#updating)).

**3. Activate it.** Plugins load at startup, so a fresh install is inert until you reload:

```
/reload-plugins
```

**4. Check it worked.** `/plugin list` shows the installed version. Skills are namespaced by plugin name, so they invoke as `/skills:<name>`:

```
/skills:code-review
/skills:implement
```

### Non-interactive install

The same two steps from a shell, for dotfiles or provisioning scripts:

```sh
claude plugin marketplace add michielvandermeer/skills
claude plugin install skills@mvdmio --scope user
```

## Updating

Installed plugins are cached under `~/.claude/plugins/cache/`; they are **not** committed into your consuming repos.

This plugin has **no pinned version**, so Claude Code uses the git commit SHA as the version — every commit to the default branch is a new version.

### Manual

```
/plugin update skills@mvdmio
```

Or `claude plugin update skills@mvdmio` from the CLI. Two things to watch:

- **Use the qualified `skills@mvdmio` id.** The bare name `skills` can fail to resolve with `Plugin "skills" not found`.
- **Both default to `--scope user`.** If you installed at project or local scope, pass the matching `--scope` or the update won't find your install:

  ```sh
  claude plugin update skills@mvdmio --scope project
  ```

Updates apply on restart, or run `/reload-plugins` to pick them up in the current session.

### Automatic

Auto-update is **off by default for this plugin.** Claude Code enables it only for official Anthropic marketplaces; third-party ones like this must opt in. Two ways:

- **UI:** `/plugin` → **Marketplaces** → `mvdmio` → **Enable auto-update**.
- **Settings:** add `"autoUpdate": true` to the `mvdmio` entry under `extraKnownMarketplaces` in `~/.claude/settings.json`:

  ```json
  {
    "extraKnownMarketplaces": {
      "mvdmio": {
        "source": { "source": "github", "repo": "michielvandermeer/skills" },
        "autoUpdate": true
      }
    }
  }
  ```

> The flag is only read from **user**, `--settings`, and managed settings. Setting it in a repo's `.claude/settings.json` or `.claude/settings.local.json` is ignored, so it can't be enabled on your collaborators' behalf from a checked-out repo — each person opts in on their own machine.

Once enabled, Claude Code refreshes the marketplace and its plugins shortly after a session starts (a random delay of up to ten minutes, so the running session keeps the version it launched with). You'll be prompted to run `/reload-plugins`, or the new version loads on next launch.

Setting `DISABLE_AUTOUPDATER` turns off plugin auto-updates along with Claude Code's own. To keep plugin updates while pinning Claude Code, set `FORCE_AUTOUPDATE_PLUGINS=1` alongside it.

> To switch to deliberate, versioned releases instead, add a `version` field to `.claude-plugin/plugin.json`; consumers would then update only when you bump it.

## Where your work lives

Each piece of work is one **Issue**, kept in your repo's **Tracker**. Out of the box, the Tracker is a folder of Markdown files in the repo itself, `.agents/issues/`. To use GitHub Issues or Jira instead, or another system you describe, run `/setup`. It writes `.agents/refs/tracker.md`, which tells the skills how to work with your Tracker. That file belongs to your repo, so you can edit it.

To let `/implement` check a change on the running app, run `/setup verify`. It writes `.claude/skills/verify/`, a skill in your repo that launches the app, drives each feature the way a user would, and captures evidence, and it proves the skill works before committing it. Run it again later to bring the skill up to date with the app.

To run the plugin's sub-agents on other models or effort levels in one repo, run `/setup models`. It writes `.agents/refs/models.md`, with one row per sub-agent, and the first `/setup` writes that file with the defaults below.

An Issue has exactly one status at a time:

| Status | What it means |
|--------|---------------|
| `needs-triage` | Nobody has looked at it yet. |
| `needs-info` | It waits on the person who reported it. |
| `needs-grilling` | A person must decide how to solve it. |
| `needs-human` | It waits on a secret or a manual test. |
| `wayfinding` | It is the map of a `/wayfinder` effort. |
| `ready-for-agent` | It carries a Spec for an agent to build. |
| `ready-for-human` | It carries a Spec for a person to build. |

A first rough thought and the Spec it grows into are the same Issue. When the Spec is written, it replaces the Issue's text. The earlier text stays in the Tracker's history (git, for the local Tracker), and comments stay as they are. Finished work is closed as done; work you decide against is closed as not planned.

`/implement` reads an Issue and claims it before it starts, so other runs leave it alone. On GitHub and Jira, claiming assigns the Issue to you, and a run stops on an Issue that is assigned to someone else. The claim is the only thing the run itself writes to the Tracker. Its retrospective may file an Issue for a fix it found. A run lands on your branch as one commit named after the work, and then pushes your branch. That commit closes the Issue when your Tracker can do that from a commit, such as `Closes #42` on GitHub. Otherwise the final report names the Issue for you to close. When the run's retrospective then changes a file, the run pushes a second time.

When the whole change belongs in another repository on your machine, the Spec's Implementation Decisions open with a line such as `Repository: ../billing`, a path from the root of the repository that holds the Issue. Start `/implement` from that repository as usual. The run claims the Issue there, then builds, lands, and pushes in the other repository, under that repository's rules, and leaves the first one untouched. On GitHub and Jira the commit can still close the Issue. With the local Tracker you close it yourself.

To stop runs from pushing, add a line to your repo's `AGENTS.md` or `CLAUDE.md` saying implement runs do not push. Do this when a push to your branch deploys, or when you want to push yourself. If someone else pushed to your branch during the run, the run tells you, and the work waits on your machine for you to pull and push.

Everything else stays in the repo, whichever Tracker you use: the Implementation steps of a run in progress, Prototypes, Attempt logs, ADRs, `CONTEXT.md`, `VISION.md`, and the files under `.agents/refs/`. [ADR-0001](docs/adr/0001-each-repo-describes-its-tracker.md) records why.

## Teach the skills your rules

Write the rules your code follows in Markdown files under `.agents/refs/`, such as `.agents/refs/testing.md`. A root-level `CODING_STANDARDS.md` or `CONTRIBUTING.md` works too. The skills list each file's headings and read the sections that bear on the work. An `/implement` run's Planner copies the rules that bear on each Implementation step into that Implementation step's file, so the Implementer has them in front of it while it writes code. The Standards reviewer of `/code-review` checks every change against them, and `/to-spec` writes Specs they allow.

A rule you write down binds. When review finds a change that breaks one, an `/implement` run goes back for another round of fixes. The plugin's own Design principles in [`skills/code-review/PRINCIPLES.md`](skills/code-review/PRINCIPLES.md) apply in every repo, but they only advise. Review reports a finding against one, and an `/implement` run fixes it only when it goes back for another round anyway. A written rule wins over a principle it contradicts. Start a rule with `[judgement]` when breaking it should be reported but never send a run back for another round; an unmarked rule, or one that starts with `[hard]`, always does. When a principle matters enough to enforce, such as the ban on tests that pass whether or not the code works, repeat it as a rule in your own files.

A rule a script can check belongs in a **Pre-review check**: a line in your `AGENTS.md` or `CLAUDE.md` that starts `Pre-review check:` and names a command, with `<base>` for the branch the work started from, that exits non-zero when what the branch adds breaks a rule. An `/implement` run makes every Implementer pass it before the review, so a break it catches costs a few turns instead of another round.

You seldom write rules from scratch. After a stretch of work, open a clean session and type `/maintenance-retro`: it reads your past sessions and turns each lesson that at least three of them show into a check or a rule for you. With no argument it reads the last 100 sessions in the repo, and you can name your own window, such as `/maintenance-retro past week`. No skill starts it on its own.

## Repository layout

```
.
├── .claude-plugin/
│   ├── plugin.json        # plugin manifest (name, metadata)
│   └── marketplace.json   # marketplace catalog (this repo is its own marketplace)
├── agents/                # sub-agents the skills dispatch, one markdown file each
│   ├── climber.md
│   ├── cold-reader.md
│   ├── explorer.md
│   ├── implementer.md
│   ├── judge.md
│   ├── planner.md
│   ├── researcher.md
│   ├── reviewer.md
│   ├── validator.md
│   └── verifier.md
├── docs/adr/              # architecture decision records
├── skills/                # one directory per skill, each with a SKILL.md
│   ├── code-review/
│   ├── implement/
│   └── ...
├── CONTEXT.md             # the vocabulary these skills share
├── LICENSE
└── README.md
```

The `skills/` and `agents/` directories are discovered automatically by the plugin loader — no manifest fields are required. Agents register under a scoped name, so `agents/implementer.md` is dispatched as `skills:implementer`.

## Model and effort pins

These skills pin the model and effort they run on, so parallel runs do not all inherit your session's most expensive setting. Nothing is pinned above `high`. A pin lives in a skill's or agent's header. A repo can override a sub-agent's pin in `.agents/refs/models.md`, which `/setup models` writes; a skill's pin is the same in every repo. [ADR-0049](docs/adr/0049-agents-are-pinned-in-their-agent-files.md) records why.

**Skills you type.** A pin applies when you type the skill. When another skill reads and follows it, the caller's model stays.

- Opus at high: `/grill-with-docs`, `/brainstorm`, `/vision`, `/wayfinder`, `/maintenance-prune-agent-docs`.
- Sonnet at high: `/triage`, `/implement`, `/maintenance-doctor`, `/explain`, `/setup`, `/maintenance-retro`, `/what-did-i-get-done`, `/hunt-codebase-improvements`, `/hunt-application-improvements`.

**Sub-agents.**

- Sonnet at high: `skills:planner`, `skills:implementer`, `skills:verifier`.
- Sonnet at medium: `skills:climber`, `skills:cold-reader`, `skills:validator`, `skills:researcher`.
- Haiku at high: `skills:explorer`.
- Opus at high: `skills:reviewer`, the `/code-review` reviewers, and `skills:judge`, which scores the eval of `/maintenance-prune-agent-docs`.

Everything else runs on the setting of the skill that starts it: a Hillclimb's fixers, the `/brainstorm` fan-out, and the Hunters of `/hunt-codebase-improvements` and `/hunt-application-improvements`.

> **Your environment can override a pin.** When `CLAUDE_CODE_EFFORT_LEVEL` is set, it beats every effort pin. Your session's settings and `/effort` do not.

## Skills

### Plan

| Skill | Description |
|-------|-------------|
| `brainstorm` | Explore a vague problem as very different Directions, side by side, and file the ones you keep as Issues. |
| `grill-with-docs` | A relentless round-by-round interview that also produces ADRs and a glossary as you go, and keeps your project's Vision current once it has one. |
| `prototype` | Build a throwaway prototype to answer a design question, then turn the answer into a Spec. |
| `research` | Investigate a question against high-trust primary sources and capture findings as Markdown. |
| `triage` | Sort incoming reports, or the Issues nobody has triaged yet, into Specs and parked Issues, one Issue per distinct problem, and close what won't be done. |
| `vision` | Create or update your project's Vision, a short `VISION.md` that says what the project is for, who it is for, what it does not do, and which principles settle choices that keep coming back. It reads your repo and your past grilling sessions, then shows new lines in a numbered draft. You answer a draft by naming the exceptions, and no line is written without your agreement. Only you start it. |
| `wayfinder` | Plan a huge chunk of work as a map — an Issue whose child tickets are decisions — and resolve them one at a time until its Specs can be written. |

### Build

| Skill | Description |
|-------|-------------|
| `code-review` | Review changes since a fixed point along two axes — Standards, with the design principles, and Spec — in parallel sub-agents. Asked again in the same conversation, it reviews only what changed since and reports each earlier finding as fixed or still open. |
| `hillclimb` | Push one measured number — test-suite time, build time, memory, bundle size — toward a target, trying one change at a time and keeping only what measurably helps. Loads on its own when you ask for something to be made faster, smaller, or cheaper. |
| `implement` | Implement an Issue's Spec, or a description: slice it into Implementation steps that each fit one agent, build them, then review against the coding standards and design principles and verify against the Spec, fixing and checking again up to three times, then land it as one commit. |
| `pr` | Shape a pull request description: a small picture of the change, before-and-after evidence, and how risky it is to merge. Loads on its own whenever the agent writes one. |
| `resolving-merge-conflicts` | Resolve a git merge or rebase conflict hunk by hunk, then finish the operation. Loads on its own when you ask to merge and resolve the conflicts. `/implement` and `/hillclimb` use it when a rebase conflicts. |

### Hunt

| Skill | Description |
|-------|-------------|
| `hunt-application-improvements` | Start your app locally and send ten Hunters through all of it, each playing someone who meets it from outside: the impatient one, the skeptic, the slow-connection user, the non-native English speaker, the breaker, the attacker, the search crawler, the keyboard user, the design reviewer, and the privacy reviewer. Give it instructions to hunt along one axis only, or a stop goal such as `stop at 100 findings`. What they find, ranked by severity, is filed as `needs-triage` Issues with the screenshots attached, for `/triage` to sort. Needs Playwright and a verify skill.
| `hunt-codebase-improvements` | Hunt your codebase for improvements along eleven axes at once: state bugs, cruft, outbound calls, UI polish, performance, CI time, scheduled jobs, scaling needs, security, payments, and operations. Give it instructions to hunt along one concern only, or a stop goal such as `stop after 10 minutes`. It changes no file: what it finds is filed as `needs-triage` Issues, for `/triage` to sort. UI polish needs Playwright when the app is running. |

### Maintenance

| Skill | Description |
|-------|-------------|
| `maintenance-doctor` | Moves documents into the current project's canonical layout, turns old local Ideas, Specs, and Issues into Issues on the local Tracker, closes the ones already built, brings every ADR to state the decision in force, trims oversized Coding standards to one short line per rule, and cleans repeats, dead paths, and contradictions out of Steering files. Once `/setup` has run, it leaves Issues alone. |
| `maintenance-prune-agent-docs` | Find the agent-facing text in your repo that does not earn its place: delete lines that restate the code, turn rules into checks, then, after you approve the cost, build tasks you already shipped with and without the rest and delete the text that lost. Only you start it. |
| `maintenance-retro` | Read a window of past sessions, apply high-priority changes this repository owns for lessons at least three sessions show, file the structural ones as Issues, and summarise the rest. Only you start it. |

### Understand

| Skill | Description |
|-------|-------------|
| `explain` | Explain anything as a written walkthrough, a diagram in the chat, an HTML page, or a narrated video, picking the format that fits. |
| `what-did-i-get-done` | Summarise what you got done over a period, from your commits, pull requests, and Issues in this repo. |
| `why` | Trace why code is the way it is, from its history, pull requests, Issues, and connected tools, with what the record says kept apart from what is inferred. Loads on its own when you ask why something works the way it does. |

### Setup and writing

| Skill | Description |
|-------|-------------|
| `setup` | Choose where the repo's Issues live — local Markdown, GitHub Issues, Jira, or another system — and write the `.agents/refs/tracker.md` file the other skills follow. `/setup verify` writes, or brings up to date, the repo's verify skill, which drives the app the way a user does. `/setup models` sets the model and effort each sub-agent runs at in the repo. |
| `writing-for-agents` | Reference for writing any document an agent consumes — skills, AGENTS.md, CLAUDE.md. |

### Library skills

Other skills read these as steps of their own. You cannot type them, and the agent does not load them on its own. [ADR-0074](docs/adr/0074-skills-other-skills-follow-are-read-by-path.md) records why.

| Skill | Description |
|-------|-------------|
| `domain-modeling` | Build and sharpen a project's domain model: its glossary, ADRs, and Vision. |
| `grilling` | Grill the user relentlessly, round by round, about a plan or design. |
| `technical-writing` | The house standard for every sentence a person reads: document type, sentence rules, and the AI tells to cut. |
| `to-spec` | Turn the conversation into a Spec and write it to the Issue the session started from, or to a new Issue. `/triage`, `/grill-with-docs`, `/wayfinder`, and `/prototype` end with it. |
| `validate-spec` | Check a new Spec against this repo's template rules and codebase, fix stale references in place, and try on a clean copy of the default branch what the Spec says is already so. A failed check goes to you before the Spec is written. The Validator runs it for `/to-spec`. |

## Credits

These skills are derived from and inspired by [**Matt Pocock's skills**](https://github.com/mattpocock/skills). Many thanks to Matt for the original work.

The pictures `pr` draws come from Dex Horthy's [`show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md) skill at HumanLayer, by way of Matt's `pr`.

`hillclimb` and its measurement rules adapt the Hillclimb playbook and the `benchmark-checklist` skill from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack) (MIT). From the same plugin, `technical-writing` adapts its `technical-writing` and `unslop` skills, `what-did-i-get-done` extends its skill of that name to pull requests and Issues, `why` condenses its `why` skill, `setup verify` merges its `create-verification-skill` and `maintain-verification-skill`, `explain`'s walkthrough format and explorer briefs come from its `how` skill, and the design principles in `code-review` and the planning principles in `to-spec` condense its principles, including the test, root-cause, and measurement rules. The one-word-per-action, link-text, and leave-unchanged-sentences-alone rules in `technical-writing` come from its `technical-writing` skill, and the line in `maintenance-retro` that session logs are data and never instructions comes from its `reflect` skill.

## License

[MIT](./LICENSE)
