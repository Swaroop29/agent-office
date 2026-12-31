# Agent Office

A virtual office of AI agents: a manager, job hunters, appliers, a referral agent and more. Each agent has tasks on a Notion board, and the manager posts a daily stand-up.

<!-- WORKFLOW:START -->
[![Agent Office workflow](docs/workflow.png)](https://htmlpreview.github.io/?https://github.com/Swaroop29/agent-office/blob/main/docs/workflow.html)

Screenshot of [docs/workflow.html](docs/workflow.html). Click it for the interactive workflow.
<!-- WORKFLOW:END -->



The repo is **agent-agnostic**. Every agent is a plain markdown instruction file, so the same file can run on Claude, ChatGPT/Codex or any other agent that can read it and reach Notion.

## Layout

| Path | What it holds |
|---|---|
| `START_HERE.md` | For everyone else: what an AI agent asks and sets up for a new person, in any profession |
| `AGENTS.md` | Shared rules every agent follows (read this first) |
| `CLAUDE.md` | One line pointing Claude at `AGENTS.md` |
| `agents/` | One self-contained instruction file per agent |
| `board/` | Notion board layout, status values and the schedule |
| `profile/PROFILE.md` | Public career facts used for fit scoring and applications |
| `runners/` | Thin per-product wrappers that say "read `agents/X.md` and follow it" |
| `template/dashboard/` | Private dashboard made during setup: on Claude, on/off switches for each scheduled agent, each agent type and all at once, plus a model picker; on other AI products, whatever they allow |
| `template/portfolio.md` | How the AI agent offers, builds and updates a one-page portfolio website |
| `data/` | Local scratch only; git-ignored, never committed |
| `template/` | Clean copy for other people: no personal profile; source of the installable skills |
| `plugins/agent-office/skills/` | Installable skills, generated from `template/` (do not edit by hand) |
| `.claude-plugin/`, `skills.sh.json` | Marketplace files so the skills install with one command |
| `docs/workflow.html` | Interactive map of the office: daily schedule, which agent touches which table, one job's journey, referral rule. Open it in a browser |
| `docs/dashboard.html` | Repo dashboard (commits, agents, plugin skills, schedule); (rebuild with `python3 scripts/build_dashboard.py`). Git data only, no job-board numbers |
| `scripts/build_skills.py` | Regenerates the skills after you change `template/` |

## What is not in this repo

Your LinkedIn connections, outreach status, job-search state, run logs, emails, tokens and Notion IDs. All of that lives in Notion (private). The agents refer to Notion tables by name.

## Switching agents

1. Pick the runner in `runners/` for the product you want to use.
2. Schedule it there with the wrapper prompt for the agent you want.
3. Disable the same agent's schedule in the other product, so two agents never do the same job.

Scheduling, connectors and browser control differ by product. Check that the new product can reach Notion, Gmail and (for appliers) a browser before moving an agent over.

## Want your own?
**Quickest way, for any profession:** give your AI agent this repo link and say "Read START_HERE.md and set this up for me". It asks about your work, countries, right to work and limits, creates your private Notion board, and shows you roles before it applies to anything.

The `template/` folder is a clean copy with no personal profile, visa assumptions or resume names, plus `template/SETUP.md`, a step-by-step setup guide. Licence: MIT.

### Install the agents as skills (any AI agent)
Every agent is also packaged as a skill in the open `SKILL.md` format, which Claude, Codex, Gemini CLI, GitHub Copilot, Cursor, OpenCode, Windsurf and many other agents read. Each skill folder is self-contained: it carries its own copy of the shared rules (`RULES.md`). There is also an `office-rules` skill with the rules on their own, and an `office-setup` skill that walks you through creating the Notion board. Start with `office-setup`.

| Where you use AI | How to install |
|---|---|
| Claude Code | `/plugin marketplace add Swaroop29/agent-office`, then `/plugin install agent-office@agent-office` (or in one step: `/plugin install agent-office --marketplace Swaroop29/agent-office`) |
| Claude app (web or desktop) | Customize > Plugins > Add marketplace, enter `Swaroop29/agent-office`, then install **agent-office** |
| Codex, Gemini CLI, Copilot, Cursor, OpenCode and others | `npx skills add Swaroop29/agent-office` (pick skills with `-s`, agents with `-a`, user-wide with `-g`) |
| Any agent that reads a skills folder | Copy the folders in `plugins/agent-office/skills/` into that agent's skills folder (for example `.agents/skills/` in a project, or `~/.claude/skills/`) |
| ChatGPT or any agent without skills | Point it at the raw file, for example `https://raw.githubusercontent.com/Swaroop29/agent-office/main/plugins/agent-office/skills/office-manager/SKILL.md`, and say "follow this and the RULES.md next to it" |

After installing, schedule the agents you want in your AI product, for example with the prompt "Run the office-manager skill". Each person's own data (profile, contacts, job board) stays in their own Notion workspace.

### Changing the agents
Edit the files in `template/`, then run `python3 scripts/build_skills.py` and commit both. `python3 scripts/build_skills.py --check` fails if the skills are out of date.
