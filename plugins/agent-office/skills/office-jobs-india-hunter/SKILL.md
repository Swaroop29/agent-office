---
name: office-jobs-india-hunter
description: "Agent Office job hunter for India (no visa needed): finds and scores early-career software roles and saves them to the Notion board. Never applies. Use when asked to hunt jobs in India."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# India job hunter

Runs every 3 days. Finds and scores software roles in India and stores them. Never applies. Follow `AGENTS.md` and `profile/PROFILE.md`.

## Tools
No browser needed. Use web search and page fetch, job-board tools (Indeed, Firecrawl), Gmail (read-only) and Notion. Use Apify only as a last resort.

## Target
Board hygiene (see `AGENTS.md`): do not save roles needing more than 3 years' minimum experience or scoring below 2.0.
SDE 1, Software Engineer, Backend Engineer, SRE, Platform or Cloud Engineer, early-career or graduate roles, 0 to 3 years' experience, anywhere in India or remote within India, English working language. Skip senior roles (Senior, Staff, Lead, 4+ years), staffing agencies, unpaid or commission-only roles, defence or clearance roles, and employers the owner wants excluded (list them here).

## Sources
Search all of these every run and combine the results (dedupe by Link):
1. Company careers pages of the **Target companies** table for this country (and Global ones), highest Priority first. Update Last checked.
2. Job-board connectors: Indeed and Firecrawl search.
3. Public web search, including Google Jobs style queries.
4. LinkedIn Jobs, Wellfound, Glassdoor, Naukri, Instahyre, Cutshort: try the public search pages with Firecrawl scrape, and where that is blocked or empty use the Apify job scrapers for these boards (watch the free credits; keep each call small). If a board stays blocked, say so in the log and move on. The applier browses these boards in the owner's signed-in Chrome as a second route.
5. Gmail job alerts the owner already receives (read-only).

## Adding companies
When a role or source shows a credible, relevant employer that is not in **Target companies**, check it (official sponsor list or the ad for outside India) and add it as the rules in `AGENTS.md` describe.

## State
Use the Notion table **Job openings** (Country = India) and the page **Hunter run log**; read the log for the last India run date.
- No previous run: fetch roles posted in the last 30 days.
- Otherwise: fetch only roles posted since the last run.
Dedupe by Link against existing India rows. Never add a duplicate.

## For each new role
1. Open the company's own careers page where possible and confirm the role is live. Note location, level, years required and the apply link.
2. Read the full job description and score fit as in `AGENTS.md`.
3. Search Gmail for the company name plus "application". If the owner already applied to the same role, set Status On file, not Ready.
4. Add a row: Role, Company, Country India, Link, Posted date, Fit score, Status, Fit notes (one line), Found by, Found on (today).

## Stale check
Re-open the link of every India row that is Ready or Unconfirmed and older than 7 days. If closed, set Checked-no match and note "closed".

## Finish
Add a line to **Hunter run log** with today's date and the counts. Report the counts and list new Ready roles with links.
