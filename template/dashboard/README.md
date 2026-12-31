# Control panel

One private page with an on/off switch, next run and model for every scheduled task, a switch for each type of agent, a main switch that pauses them all, plus links to the person's Notion boards.

On Claude, create it automatically as part of the setup. `control-panel.html` uses Claude's own scheduled tasks, so other products need the check in "Other AI products" below.

## On Claude
Do this once the Notion board exists. If no tasks are scheduled yet, the page says so and fills in later.

1. Copy `control-panel.html`. Change only the `settings` block near the top:
   - `boards`: paste the person's own Notion links. A board with an empty `url` is hidden.
   - `chat`: change the starter prompts to suit their profession.
   - `namePrefix`: the text their scheduled task names start with. It is hidden on the page.
   - `groups`: the agent types that get their own switch. A task joins the first group with a `match` word in its name; the rest go under "Other".
   - `models`: current Claude model ids and names, if these are out of date.
2. Publish it as a new artifact with this declaration:
   ```json
   {"mcp": {"servers": [{"server": "Claude Code Remote", "tools": ["list_triggers", "update_trigger"]}]}}
   ```
   The page can list tasks and change them. It cannot create, run or delete one.
3. Keep it private. Each person needs their own copy; never reuse the repo owner's page.
4. Ask the person to open it and allow the Claude Code Remote connector when asked.
5. If they have a scheduled task, ask them to turn it off and on again, and check that the change shows in their scheduled tasks. Check that each task sits under the right type; adjust `groups` if not.

If the switches don't load, the page says why. Some accounts or organisations don't offer that connector to pages; then the person manages tasks in Claude itself.

Never put a phone number, email, pay, password or other private detail in the page.

## Other AI products
Check your own tools and the product's current help pages; don't rely on memory. Answer two questions:
1. Can you publish a private page or app for this person?
2. Can that page list this product's scheduled tasks and turn them on or off, using the person's own sign-in?

Then use the first option that is true:
- **Both yes:** build the same page with this product's own connection in place of the `callTool` lines. Test one switch before you call it done.
- **Only a private page:** publish it with the board links, the chat starters (change the claude.ai links to this product's) and a link to the product's schedule screen. Leave the switches and model menus out.
- **Neither:** add a **Dashboard** section at the top of the person's **AI Agent Office** page in Notion, with links to the boards, the list of agents and when each one runs, and a link to the product's schedule screen.

Tell the person which one they got and why. Never ask for a password, API key or token to make the switches work, and never put one in a page.
