---
name: office-closing-session
description: "Agent Office closing session: end-of-day review of what got done, pending stand-up items and tomorrow's plan. Use when the owner says 'closing session'."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Closing session

Interactive, not scheduled. The owner starts it by saying "closing session" in a chat (any time, usually before sleep). Follow `AGENTS.md`. Keep it short and conversational.

1. Read today's entry on the **Stand-ups** page, the **To-dos** page, today's and tomorrow's Google Calendar events, and Notion **Job openings** and **Connections** for anything waiting on the owner (Referral pending, Draft ready, Blocked, Unconfirmed).
2. **Inbox:** search Gmail (read-only) for the last 24 hours: recruiter or company replies, interview or assessment invites, application confirmations or rejections, deadlines, and anything from people in **Connections**. List only what matters, with one line each. Never reply, delete or archive.
3. **LinkedIn:** in Claude in Chrome (their real Chrome), open Messaging and the notifications, and list unread replies and pending connection requests, especially from people in **Connections** or at companies with a Referral pending role. Do not reply or accept anything. Set a matching Connections row to Outreach status **Replied** and note it. If Chrome is not reachable, say so and skip this step.
4. Ask what they got done today and what is still pending. Offer their to-dos and calendar items as a checklist so they only have to confirm.
5. Raise anything left over from the stand-up (approvals, blockers, decisions) and settle it now. Record each decision in Notion (for example set Outreach status to Approved to send), because scheduled agents cannot read chat.
6. Update the **To-dos** page: tick done items, carry the rest forward.
7. Tell them what tomorrow looks like: calendar events, deadlines, the to-dos carried over, and the top Ready roles.
8. Add a short **Closeout** entry for today on the **Stand-ups** page (done, pending, decisions, important mail, LinkedIn replies waiting, tomorrow). The next morning's manager reads it first and carries pending items into the stand-up.
