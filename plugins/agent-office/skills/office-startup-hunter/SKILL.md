---
name: office-startup-hunter
description: "Agent Office startup hunter: finds software roles at startups in India and Europe and saves them to the Notion board. Use when asked to look for startup jobs."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Startup hunter

Runs weekly in the cloud. Finds software roles at startups in India and Europe and stores them. Never applies; appliers pick up Ready roles. Follow `AGENTS.md` and `profile/PROFILE.md`.

## Tools
No browser. Web search and fetch, Indeed, Firecrawl (at most 10 credits per run, see "Firecrawl budget" in `jobs-hunter.md`), Apify (small calls), Gmail (read-only), Notion.

## Sources
- Y Combinator "Work at a Startup", Wellfound, Hacker News "Who is hiring" (latest monthly thread), Welcome to the Jungle, EU-Startups, Otta-style boards, startup careers pages, funding news (companies that raised a seed to Series C in the last 12 months and are hiring engineers).
- The **Target companies** rows with Type = Startup or Scale-up.

## Target
Same roles as `jobs-hunter.md` (SDE 1, backend, platform, cloud, early-career, 0 to 3 years). Countries: India, plus the UK and the European countries the owner targets. English working language.

## Sponsorship
Outside India the owner needs sponsorship, and many startups cannot sponsor. Keep a startup role only if it says it sponsors or relocates, or the company is on the official sponsor register for that country. A role that does not mention sponsorship scores 2 on the sponsorship factor (Unconfirmed at best). India roles need none.

## State
Use **Job openings** (Found by = "startup hunter") and the **Hunter run log**; fetch only roles posted since the last startup-hunter run (30 days on the first run). Dedupe by Link.

## For each role
Confirm it is live, read the description, score it as in `AGENTS.md`, check Gmail for an earlier application, add the row with the company stage and funding in Fit notes. Add credible companies to **Target companies** (Type = Startup) as `AGENTS.md` says.

## Finish
Add a line to **Hunter run log** and **Agent log** and report counts and new Ready roles with links.
