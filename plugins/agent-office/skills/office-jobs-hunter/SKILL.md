---
name: office-jobs-hunter
description: "Agent Office job hunter for one country (the prompt names COUNTRY): finds and scores roles that match the person, checks visa sponsorship where needed and saves them to the Notion board. Never applies. Use when asked to hunt jobs in a country."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Job hunter (any country)

One scheduled task per country: main countries every 3 days, the others weekly (see `board/schedule.md`). The task prompt names the country (COUNTRY). Finds and scores roles for that country and stores them. Never applies. Follow `AGENTS.md` and `profile/PROFILE.md`.
(People who can work in India without a visa can use `jobs-india-hunter.md` for India.)

## Tools
No browser. Use web search and page fetch, job-board tools (Indeed, Firecrawl), Gmail (read-only) and Notion. Use Apify only as a last resort.

## Company feeds (run this first, it is free)
Only for software and technology jobs, and only if you have a copy of the repo that can run the script. Otherwise skip this section.
Run `python3 scripts/company_feeds.py --country COUNTRY --days N` in the repo copy, with N = days since this country's last run. Use 30 when the run log shows no earlier run of this country that mentions "company feeds". Name "company feeds" and its count in your run log line. It reads the employers' own public job feeds listed in `board/company-feeds.json`, and spends no credits.
- Read the full ads with `python3 scripts/company_feeds.py --read LINK LINK ...` (several links at once) before scoring. Do not open these links with page fetch: it waits for a permission. A job in the feed is live, so this also confirms it is open. The years and flags in the list come from simple rules and can be wrong.
- Companies in that file need no separate careers-page check. Check the other Target companies as before.
- If it says no board could be read, note it in the run log and carry on with the other sources.
- When you find a relevant employer that uses Greenhouse, Lever, Ashby or SmartRecruiters, name it and its board id in the run log so the owner can add it. Do not edit the repo during a run.

## Firecrawl budget
Firecrawl credits are shared by every agent and run out. Spend **at most 10 credits per run**, and add up the listed price before each call.
- Use free tools first: the company feeds, web search, normal page fetch, the Indeed connector and Gmail alerts. Use Firecrawl only for gaps they leave.
- Use page fetch only for links that a search or a connector returned in this run. Any other address (typed, guessed or saved earlier) can stop the run to wait for a permission nobody is there to give. Reach those pages through a web search, or a 1-credit Firecrawl scrape if the budget allows.
- Best value: the Indeed source inside Firecrawl (provider `indeed-com`, `jobs/search`), listed at 5 credits a search for up to 100 jobs. Set `country`, `title`, `posted_within_days` and `limit` 50 or more. It has no Finland site.
- A page scrape is 1 credit. A web search is 2 credits per 10 results; ask for at most 10 and use the `instant` lane.
- `jobs_search` can spend up to 200 credits in one call by default. Use it only with `max_credits` set to what is left of the 10.
- Some sources charge **per job returned**: `hirebase` 2, `crustdata` 4, `theirstack` 9. Use them only with a `limit` that fits the budget.
- When Firecrawl reports no credits or a quota error, stop using it for this run and carry on with the free tools.
- Write the credits spent, or "Firecrawl empty", in the run log line.

## Target
Board hygiene (see `AGENTS.md`): do not save roles needing more than the most years of experience set in **My agent rules** or scoring below 2.0.
Search for the job titles, level, years, languages and industries on **My agent rules**, in COUNTRY. If that page has no titles, stop and ask; do not assume a field. Always skip unpaid roles, titles they excluded and companies they excluded.

## Sponsorship
Use this only for countries where the Profile page says they need sponsorship. Where they can already work, score this factor on location alone.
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
1. Company careers pages of the **Target companies** table: rows for this country and Global rows, highest Priority first. Update Last checked.
2. Job-board connectors: the Indeed connector first, then Firecrawl within its budget.
3. Public web search, including Google Jobs style queries.
4. LinkedIn Jobs, Wellfound, Glassdoor: find their postings through web search, and where that is empty use the Apify job scrapers for these boards (watch the free credits; keep each call small). If a board stays blocked, say so in the log and move on. The applier browses these boards in the owner's signed-in Chrome as a second route.
5. Gmail job alerts the owner already receives (read-only).

## Adding companies
When a role or source shows a credible, relevant employer that is not in **Target companies**, check it (and its sponsorship, if they need it) and add it as the rules in `AGENTS.md` describe.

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
