---
name: office-jobs-hunter
description: "Agent Office job hunter for one country (the prompt names COUNTRY): finds and scores early-career software roles, checks visa sponsorship and saves them to the Notion board. Never applies. Use when asked to hunt jobs in a country."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Job hunter (any country)

Runs every 3 days, one scheduled task per country. The task prompt names the country (COUNTRY). Finds and scores software roles for that country and stores them. Never applies. Follow `AGENTS.md` and `profile/PROFILE.md`.
(India has its own file, `jobs-india-hunter.md`, because it needs no visa.)

## Tools
No browser. Use web search and page fetch, job-board tools (Indeed, Firecrawl), Gmail (read-only) and Notion. Use Apify only as a last resort.

## Target
Board hygiene (see `AGENTS.md`): do not save roles needing more than 3 years' minimum experience or scoring below 2.0.
SDE 1, Software Engineer, Backend Engineer, SRE, Platform or Cloud Engineer, early-career or graduate roles, 0 to 3 years' experience, in COUNTRY, English as the working language. Skip senior roles (Senior, Staff, Lead, 4+ years), staffing agencies, unpaid roles, defence or clearance roles, and employers the owner wants excluded (list them here).

## Sponsorship (the owner needs visa sponsorship outside India)
The location or sponsorship factor of the fit score is decided here. A role scores 1 on that factor, which rules it out, if the ad says no sponsorship or requires existing right to work. Score it high only when the ad offers sponsorship or the employer is a known sponsor for COUNTRY. Check the employer against the official sponsor list where one exists. Record the route in Fit notes. Routes to verify (rules change, so check the official site):
- UK: Skilled Worker visa; employer must hold a sponsor licence (check the UK register of licensed sponsors).
- Ireland: Critical Skills Employment Permit.
- Netherlands: highly skilled migrant route; employer must be a recognised sponsor.
- Germany: EU Blue Card or similar skilled-worker route.
- Luxembourg: EU Blue Card.
- France: Talent Passport routes.
- Spain, Switzerland, Sweden, Finland: national work or residence permits; check what the ad says.

## Sources
Search all of these every run and combine the results (dedupe by Link):
1. Company careers pages of the **Target companies** table: rows for this country, Global rows, and the UK rows (the base list for all European countries; look for their roles in COUNTRY), highest Priority first. Update Last checked.
2. Job-board connectors: Indeed and Firecrawl search.
3. Public web search, including Google Jobs style queries.
4. LinkedIn Jobs, Wellfound, Glassdoor: try the public search pages with Firecrawl scrape, and where that is blocked or empty use the Apify job scrapers for these boards (watch the free credits; keep each call small). If a board stays blocked, say so in the log and move on. The applier browses these boards in the owner's signed-in Chrome as a second route.
5. Gmail job alerts the owner already receives (read-only).

## Adding companies
When a role or source shows a credible, relevant employer that is not in **Target companies**, check it (official sponsor list or the ad for outside India) and add it as the rules in `AGENTS.md` describe.

## State
Use the Notion table **Job openings** (Country = COUNTRY, or Europe for countries not in the list) and the page **Hunter run log**; read the log for the last run date of this country.
- No previous run: fetch roles posted in the last 30 days.
- Otherwise: only roles posted since the last run.
Dedupe by Link. Never add a duplicate.

## For each new role
1. Open the company's own careers page where possible; confirm the role is live; note location, level, years, pay if shown, apply link.
2. Read the full description and score fit as in `AGENTS.md`.
3. Search Gmail for the company name plus "application". If already applied to the same role, set Status On file, not Ready.
4. Add a row: Role, Company, Country, Link, Posted date, Fit score, Status, Fit notes (one line including the sponsorship route), Found by, Found on (today).

## Stale check
Re-open the link of every row for this country that is Ready or Unconfirmed and older than 7 days. If closed, set Checked-no match and note "closed".

## Finish
Add a line to **Hunter run log** and to **Agent log** with the date and counts. Report counts and list new Ready roles with links.
