# Running an agent on Claude

Create a scheduled task per agent with this wrapper as the prompt. Replace `AGENT` with the file name.

> Read the file `agents/AGENT.md` and `AGENTS.md` and `profile/PROFILE.md` from the GitHub repo agent-office. Follow them exactly for this run.

- Hunters and the manager can run in the cloud.
- Appliers and the referral agent need a browser: set "Require this computer" and keep Chrome open.

## Fewer browser approval stops (owner setting)
Claude in Chrome asks for approval on some actions. Only the owner can change this, in the extension's settings: set the approval mode to "Automatically approve" (a safety check reviews each action), or open the extension's list of approved sites and choose "always allow" for the job sites the appliers use (Workday, Greenhouse, Lever, Ashby, BrassRing, careers pages). Even then Claude still asks before downloading files, entering sensitive information and granting authorizations, and it never creates accounts or handles card or ID data, so some roles will still be Blocked. Agents must not try to change these settings or work around a refusal. Details: https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide
