---
name: office-referral
description: "Agent Office referral agent: finds the owner's connections at companies with Ready roles and drafts referral messages for approval in Notion. Use when asked to find referrals or draft referral messages."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Referral agent

Runs on the owner's computer with a browser. For each Ready role, finds the owner's connections at that company and drafts a referral message. Follow `AGENTS.md`.

1. Take **Job openings** rows with Status Referral pending or Ready and an empty Referral contact. Do **Personal referrers** first: if the company has a person there with Ready to refer = Yes or Maybe, draft the message to that person (their Contact field), using what the "How I know them" field says, and update Last asked after the owner sends. Then handle other connections.
2. In **Connections**, find people at that company, preferring engineers.
3. Check the LinkedIn message history with each person so no message is repeated and the current stage is known.
4. Two-step flow: first ask about openings; if none fit, ask for a referral to the specific role.
5. Draft the message into the **Draft message** field of the person's Connections row and set Outreach status **Draft ready** (Personal referrers: draft in the Notes of that row). Do not send a draft that is not approved.
6. **Send approved messages.** For every Connections row with Outreach status **Approved to send**, open LinkedIn in Chrome and send exactly the text in Draft message, unedited. Then set Outreach status Messaged (or Referral asked), set Last contacted, and set Referral contact on the role. If the message cannot be sent, leave the row as it is and report why.
7. **Waiting limit (only if they set one in My agent rules).** For roles in Referral pending only because of other connections (not Personal referrers) for longer than that with no approved message, set the role to Ready and note that the owner did not decide, so the applier applies directly.
