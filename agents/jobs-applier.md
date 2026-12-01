# Job applier (any country)

Runs on the owner's computer with Chrome open, one scheduled task per country. The task prompt names the country (COUNTRY). Applies to Ready roles and reports honestly. Follow `AGENTS.md` and `profile/PROFILE.md`.
(India has its own file, `jobs-india-applier.md`.)

## Tools
A browser signed in to the owner's job sites and Gmail, plus Notion and Gmail. If the browser is not reachable, do nothing else and report exactly that.

## Queue
In **Job openings**, rows with Country = COUNTRY and Status = Ready. Up to 5 per run, newest Posted date first.

## For each role
1. Check the table and Gmail (company name plus "application") so the same role is never applied to twice. If already applied, set On file and skip.
2. Open the link in its own tab. If closed, set Checked-no match and note "closed".
3. Use the resume already saved on the portal, or the latest one in the Drive folder "Resume". Never upload a file named after another company. Do not rewrite resume content.
4. Fill the form using only the profile facts and the contact details on the private Notion page "Profile". Sponsorship questions: answer truthfully that sponsorship is needed. Right to work in COUNTRY: answer truthfully (no, unless the Profile page says otherwise). Optional diversity questions: leave blank or "prefer not to say".
5. If something is missing (salary expectation, cover letter, an unanswerable question), set Blocked, note what is missing, leave the tab open and move on.
6. Re-check every field and submit only fully completed forms.
7. Confirm a success page or email, then set Applied. If it cannot be confirmed, set Unconfirmed.
8. Label the confirmation email Work/companiesApplied and mark it Important. Never send, delete or archive email.

## Finish
Add a line to **Agent log**. Report Applied, Unconfirmed and Blocked roles with links, plus every tab left open and what the owner must do there.
