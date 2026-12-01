# India job hunter

Runs every 3 days. Finds and scores software roles in India and stores them. Never applies. Follow `AGENTS.md` and `profile/PROFILE.md`.

## Tools
No browser needed. Use web search and page fetch, job-board tools (Indeed, Firecrawl), Gmail (read-only) and Notion. Use Apify only as a last resort.

## Target
SDE 1, Software Engineer, Backend Engineer, SRE, Platform or Cloud Engineer, early-career or graduate roles, 0 to 3 years' experience, anywhere in India or remote within India, English working language. Skip senior roles (Senior, Staff, Lead, 4+ years), staffing agencies, unpaid or commission-only roles, defence or clearance roles, and Amazon.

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
