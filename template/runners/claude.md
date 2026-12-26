# Running an agent

No GitHub account or copy of the repo is needed. The instructions are read from the public repo; everything about the person comes from their own private Notion.

Create one scheduled task per agent with this prompt. Replace `AGENT` with the file name (for example `jobs-hunter`) and fill in `<country name>` for hunters and appliers. Delete the country line for other agents.

> Run one of my Agent Office agents. First open and read these in full:
> 1. https://raw.githubusercontent.com/Swaroop29/agent-office/main/template/AGENTS.md
> 2. https://raw.githubusercontent.com/Swaroop29/agent-office/main/template/agents/AGENT.md
> 3. My Notion pages **Profile** and **My agent rules**, under **AI Agent Office**
>
> COUNTRY = <country name>
>
> Follow them for this run. My Notion pages win wherever they differ from the web files, including job titles, countries, scoring and how much you may do without asking. Where a file mentions `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`, use my Profile page. Skip a step that needs a script or a repo copy you don't have. Use only the `template/` files, never the rest of that repo: it holds another person's details. If you can't open one of the three items above, stop, do nothing else, and write in my Agent log which one failed.

- Hunters and the manager can run in the cloud.
- Appliers and the referral agent need a browser the agent can control. On Claude, set "Require this computer" and keep Chrome open.
- Run each prompt once by hand before scheduling it, and check that it could open all three items.
