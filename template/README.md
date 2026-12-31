# Agent Office

A template for a virtual office of AI agents: a manager, job hunters, appliers, a referral agent and more. Each agent has tasks on a Notion board, and the manager posts a daily stand-up.

The repo is **agent-agnostic**. Every agent is a plain markdown instruction file, so the same file can run on Claude, ChatGPT/Codex or any other agent that can read it and reach Notion.

## Layout

| Path | What it holds |
|---|---|
| `AGENTS.md` | Shared rules every agent follows (read this first) |
| `CLAUDE.md` | One line pointing Claude at `AGENTS.md` |
| `agents/` | One self-contained instruction file per agent |
| `board/` | Notion board layout, status values and the schedule |
| `profile/PROFILE.md` | Public career facts used for fit scoring and applications |
| `runners/` | Thin per-product wrappers that say "read `agents/X.md` and follow it" |
| `dashboard/` | Private dashboard made during setup: on Claude, on/off switches for each scheduled agent, each agent type and all at once, plus a model picker; on other AI products, whatever they allow |
| `portfolio.md` | How the AI agent offers, builds and updates a one-page portfolio website |
| `data/` | Local scratch only; git-ignored, never committed |

## What is not in this repo

Your LinkedIn connections, outreach status, job-search state, run logs, emails, tokens and Notion IDs. All of that lives in Notion (private). The agents refer to Notion tables by name.

## Switching agents

1. Pick the runner in `runners/` for the product you want to use.
2. Schedule it there with the wrapper prompt for the agent you want.
3. Disable the same agent's schedule in the other product, so two agents never do the same job.

Scheduling, connectors and browser control differ by product. Check that the new product can reach Notion, Gmail and (for appliers) a browser before moving an agent over.

## Start here
Read `SETUP.md`. You don't need GitHub or a copy of this repo: your details go on private Notion pages. Licence: MIT.
