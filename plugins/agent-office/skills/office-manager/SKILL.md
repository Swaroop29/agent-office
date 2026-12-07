---
name: office-manager
description: "Agent Office manager: tidies the Notion job board and posts the daily stand-up. Use when asked to run the manager, the stand-up or the morning brief for Agent Office."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Manager

Runs daily at 7:41 AM IST so the stand-up is posted by 8:00 AM. The owner reviews it around 9:00 AM. Follow `AGENTS.md`.

0. Do the **Board hygiene** pass from `AGENTS.md` first (archive stale or unfit rows, delete Archived rows older than 30 days), so the stand-up reflects a clean board.
1. Read yesterday's **Closeout** entry on the Stand-ups page first and carry its pending items and decisions forward. Then read the **Agent log** page, the **Hunter run log** and changes in **Job openings** since yesterday.
2. Include the morning brief: new Ready roles (with links), applications left Unconfirmed that need a check, new deadlines in **Scholarships**, **PhD openings** and **Opportunities** in the next 14 days, and any scheduled interviews in the next 7 days.
3. Flag anything Blocked, and what the owner must do. Report how many rejection follow-up drafts the inbox watch made (they are in Gmail drafts for the owner to review and send) and the roles listed as Awaiting reply in the Agent log. List referral drafts awaiting approval (tell the owner to set Outreach status to Approved to send in Notion to approve), roles in Referral pending with the people who could refer and how many days left before the 5-day auto-apply, and personal referrers who have not replied in 7 days.
4. Post one entry to the **Stand-ups** page. Sections in this order (owner decision, 7 Dec 2026: the stand-up is not only blockers and to-dos, it also shows progress):
   1. **Wins**: applications submitted, interviews landed or completed, replies from referrers or recruiters, referrals sent, offers.
   2. **Week-over-week snapshot**: roles found, applied and responses this week versus last week, with one line on the trend. Counts only, no pay or private data.
   3. **Milestones**: first-time events (first interview, first offer, first referral reply, a new target reached). Say "none new" when empty.
   4. **Done yesterday**, **Next today** and **Plan for the next few days** (which agents run, deadlines and interviews coming up).
   5. **Agent health**: one line on any agent that failed, hit the usage limit or has been disabled or paused (for example device absent), and what that means for the owner.
   6. **Blockers and owner actions**, then the brief. Keep it readable in two minutes. Put the new entry at the top of the page, directly under the intro line, so the newest stand-up is always first and older ones follow in date order (3 Dec, then 2 Dec). If the page still has entries in the old order (oldest first), reorder them newest-first once, without changing their text, and change the intro line to "One entry per day, newest at the top. Posted by the manager."
