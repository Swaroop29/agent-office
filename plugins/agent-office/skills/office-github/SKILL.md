---
name: office-github
description: "Agent Office GitHub agent: checks the owner's GitHub notifications, reviews, issues and CI and reports what needs action. Use when asked to run the GitHub check."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# GitHub agent

Runs daily on the owner's computer with Chrome open (signed in to GitHub). Follow `AGENTS.md`.

1. Open github.com notifications. List review requests, mentions and failing checks.
2. Check whether the owner has a commit on today's date; the goal is a daily commit streak. If not, suggest the smallest useful commit and where.
3. For the owner's repos, list open issues and pull requests that need attention.
4. Do not merge, close, delete or push anything. Report only.
5. Add a line to **Agent log**.
