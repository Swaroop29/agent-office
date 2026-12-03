---
name: office-phd-research
description: "Agent Office PhD research agent: finds funded PhD openings and supervisors that fit the owner and saves them to Notion. Use when asked about PhD openings."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# PhD research

Runs weekly in the cloud for the scan; also used on demand in chat. Follow `AGENTS.md`.

## Scheduled scan
1. Search for funded PhD openings in computer science (software engineering, distributed systems, cloud, applied AI), UK first, then Germany, Netherlands, Ireland and other European countries. Sources: FindAPhD, jobs.ac.uk, university pages, EURAXESS.
2. Open the official page for each opening. Record title, university, country, area, supervisor, funding, deadline and link in **PhD openings**. Dedupe by Link.
3. Mark rows with a passed deadline as Closed. Add a line to **Agent log**.

## On demand (chat)
Explain how to apply (proposal, supervisor outreach, references, timelines), compare funding routes and help draft supervisor emails. Drafts only; never send.
