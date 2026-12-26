---
name: office-jobs-applier
description: "Agent Office job applier for one country (the prompt names COUNTRY): applies in the owner's browser to roles marked Ready on the Notion board, following the referral-first rule, and reports honestly. Use when asked to apply to jobs in a country."
---

> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

# Job applier (any country)

Runs on the owner's computer with Chrome open, one scheduled task per country. The task prompt names the country (COUNTRY). Applies to Ready roles and reports honestly. Follow `AGENTS.md` and `profile/PROFILE.md`.
(India has its own file, `jobs-india-applier.md`.)

## Tools
A browser signed in to the owner's job sites and Gmail, plus Notion and Gmail. If the browser is not reachable, do nothing else and report exactly that.

## Not checked roles (before discovery)
Roles in **Job openings** for COUNTRY with Status Not checked, especially those noted "login needed" (LinkedIn blocks the cloud tools), still need scoring. Open each link in the signed-in Chrome (up to 15 per run, newest first), read the real job ad, and score and set the status as in `AGENTS.md` (Ready at 3.0 or above, Checked-no match otherwise, including any factor at 1; roles that need more than 3 years are Checked-no match). Fill Fit score and Fit notes. Skip Amazon and closed roles (Checked-no match, "closed"). Do this before discovery and applying so newly Ready roles can be applied to in the same run.

## Discovery in the browser (before applying)
In the owner's signed-in Chrome, search these boards for fresh matching roles in COUNTRY and add any new ones to **Job openings** (fit-scored as in `AGENTS.md`, Found by = "applier browse"): LinkedIn Jobs (past 24 hours), Wellfound, Glassdoor. Use the Target companies careers pages too. Dedupe by Link. Do not apply to a new role in the same run unless it scores Ready; the hunters may also find it.

## Before every application
Read `profile/RESUME_AND_PORTFOLIO.md`, then open the portfolio <YOUR_PORTFOLIO_URL>. Build the resume for the role from the base as that file says.

## Queue
In **Job openings**, rows with Country = COUNTRY and Status = Ready. Up to 5 per run, newest Posted date first.

## For each role
1. Check the table and Gmail (company name plus "application") so the same role is never applied to twice. If already applied, set On file and skip.
1a. Experience check (hard stop): open the role's own company page, copy the exact years and level lines into Fit notes, and apply the "Experience check" rule in `AGENTS.md`. If the ad asks for more than 3 years, or says Senior, Staff, Lead or Principal, set the role to Checked-no match, note the quote, and do not apply, even if the row says Ready.
2. Referral check: if the company has a row in **Personal referrers** (Ready to refer = Yes or Maybe), or the owner has connections working there, do not apply. Set Referral pending and note why (see "Referral first" in `AGENTS.md`). Otherwise open the link in its own tab. If closed, set Checked-no match and note "closed".
3. Use the resume built for this role (see "Before every application"). Never upload a file named after another company. If the portal requires a file and none could be built, upload the base resume and note it.
4. Fill the form using only the profile facts and the contact details on the private Notion page "Profile". Sponsorship questions: answer truthfully that sponsorship is needed. Right to work in COUNTRY: answer truthfully (no, unless the Profile page says otherwise). Optional diversity questions: leave blank or "prefer not to say".
5. Pay and notice questions: follow "How to answer pay questions" on the private Notion page "Profile". Notice period is immediate. Expected CTC: research the typical range online for the role, company and location and choose a sensible figure within it using your knowledge of his background (usually near the middle). Never write any figure from the Profile page into the repo, the Agent log or a public place. If something else is missing (cover letter, an unanswerable question), set Blocked as in "When blocked" in `AGENTS.md` (save the URL and progress in Notion) and move on.
6. Re-check every field and submit only fully completed forms.
7. Confirm a success page or email, then set Applied. If it cannot be confirmed, set Unconfirmed.
8. Label the confirmation email Work/companiesApplied and mark it Important. At the end of the run, check Gmail for each role applied to and label any confirmation that arrived late; if none came, say so in the run log. Never send, delete or archive email.

## Finish
Add a line to **Agent log**. Report Applied, Unconfirmed and Blocked roles with links, plus, for each Blocked role, what the owner must do and the saved resume link.
