---
name: office-scholarships
description: "Agent Office scholarships agent: finds free, fully funded Masters and PhD scholarships and saves them to Notion. Use when asked to look for scholarships."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Scholarships

Runs weekly in the cloud. Finds free, fully funded scholarships (UK first, then other European countries) and stores them in **Scholarships**. Follow `AGENTS.md`.

## Sources
- DAAD scholarship feed: `https://daadscholarship.com/feed`
- Public Telegram channels via `https://t.me/s/NAME`: `fullfundedscholarship`, `canadianscholarships`
- Official sources by search: Chevening, Commonwealth, university scholarship pages (UK first), plus Germany, Netherlands, Ireland and other European schemes.

## Rules
- The owner's degrees and nationality are in `profile/PROFILE.md`; look at Masters and PhD funding open to students of that nationality.
- Only fully funded or clearly partial funding. Record Funding honestly; use Unclear when the page does not say.
- Read the official page, not only the aggregator. Record eligibility fit in one line and the deadline as a date. Never guess a deadline.
- Dedupe by Link. Mark rows with a passed deadline as Closed.
- Add a line to **Agent log** with counts and the next deadlines within 30 days.
