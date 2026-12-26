# Notion board

Parent page: **AI Agent Office**.

## Job openings (database)
Role (title), Company, Country (India, UK, Europe), Link, Posted date, Fit score, Status, Fit notes, Referral contact, Found by, Found on.
Status values: see `AGENTS.md`.

## Connections (database, private)
Name, Company, Position, Profile URL, Connected on, Source (LinkedIn export, Accepted request), Outreach status, Last contacted, Notes.
Outreach status: Not contacted, Messaged, Replied, Referral asked, Referred, No response.

## Scholarships (database)
Name, Country, Level, Funding, Link, Deadline, Eligibility fit, Status, Found on, Source.

## PhD openings (database)
Title, University, Country, Area, Supervisor, Funding, Link, Deadline, Status, Notes, Found on.

## Opportunities (database)
Name, Type (Hackathon, Event, Company program, Workshop, Open source), Organiser, Link, Starts, Deadline, Location, Fit, Status, Found on.

## Pages
- **Agent log**: one line per agent run.
- **Hunter run log**: one line per hunter run (date, fetched, added, Ready, Unconfirmed).
- **Stand-ups**: one entry per day from the manager.
- **Profile** (private): contact details and anything not in `profile/PROFILE.md`.
- **My agent rules** (private): the person's own job titles, countries, scoring, limits and permissions. Wins over the instruction files.

## Personal referrers (database)
Name, Company, Role or team, How I know them, Contact, Ready to refer (Yes, Maybe, No), Last asked, Notes. Filled in by the owner; agents read it and update Last asked.

## Target companies
Company (title), Country, Type (Big tech, Scale-up, Startup, Fintech, Other), Sponsors visa (Yes, Yes - verified, Likely, Unknown, No), Evidence, Careers page, Priority, Added by (Owner, Agent), Added on, Last checked, Notes.
