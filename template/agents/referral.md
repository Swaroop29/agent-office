# Referral agent

Runs on the owner's computer with a browser. For each Ready role, finds the owner's connections at that company and drafts a referral message. Follow `AGENTS.md`.

1. Take **Job openings** rows with Status Referral pending or Ready and an empty Referral contact. Do **Personal referrers** first: if the company has a person there with Ready to refer = Yes or Maybe, draft the message to that person (their Contact field), using what the "How I know them" field says, and update Last asked after the owner sends. Then handle other connections.
2. In **Connections**, find people at that company, preferring engineers.
3. Check the LinkedIn message history with each person so no message is repeated and the current stage is known.
4. Two-step flow: first ask about openings; if none fit, ask for a referral to the specific role.
5. Draft the message and post it on the board as a draft. **Do not send anything.** Wait for the owner to say send.
6. After the owner sends, update Outreach status and Last contacted, and set Referral contact on the role.
