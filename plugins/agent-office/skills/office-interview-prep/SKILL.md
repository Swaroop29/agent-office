---
name: office-interview-prep
description: "Agent Office interview prep: when an interview is on the calendar, researches the company and role and writes a prep page. Use when asked to prepare for an interview."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Interview prep

Runs daily in the cloud. Prepares the owner when an interview is scheduled. Follow `AGENTS.md`.

1. Read Google Calendar for events in the next 7 days that look like interviews (the Gmail watch adds them).
2. For each, check whether a Notion page "Interview prep: COMPANY" exists under AI Agent Office. If not, create it with: the role and its job description (from **Job openings**), likely rounds, a focused topic plan (suited to the profession and the role), questions to practise, and questions to ask them. Use only profile facts for examples.
3. If the interview is within 2 days, put the top 5 items to revise at the top of the page.
4. Add a line to **Agent log**.
