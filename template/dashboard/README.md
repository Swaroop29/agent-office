# Control panel (optional, Claude only)

One private page with an on/off switch, next run and model for every scheduled task, plus links to the person's Notion boards.

**It only works on Claude.** The switches use Claude's own scheduled tasks. On ChatGPT, Codex or Gemini, skip this and use that product's own schedule screen.

## Steps for the AI agent
Do this after the scheduled agents and the Notion board exist.

1. Copy `control-panel.html`. Change only the `settings` block near the top:
   - `boards`: paste the person's own Notion links. A board with an empty `url` is hidden.
   - `chat`: change the starter prompts to suit their profession.
   - `namePrefix`: the text their scheduled task names start with. It is hidden on the page.
   - `models`: current Claude model ids and names, if these are out of date.
2. Publish it as a new artifact with this declaration:
   ```json
   {"mcp": {"servers": [{"server": "Claude Code Remote", "tools": ["list_triggers", "update_trigger"]}]}}
   ```
   The page can list tasks and change them. It cannot create, run or delete one.
3. Keep it private. Each person needs their own copy; never reuse the repo owner's page.
4. Ask the person to open it and allow the Claude Code Remote connector when asked.
5. Ask them to turn one task off and on again, and check that the change shows in their scheduled tasks.

If the switches don't load, the page says why. Some accounts or organisations don't offer that connector to pages; then the person manages tasks in Claude itself.

Never put a phone number, email, pay, password or other private detail in the page.
