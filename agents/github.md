# GitHub agent

Runs daily on the owner's computer with Chrome open (signed in to GitHub). Follow `AGENTS.md`.

1. Open github.com notifications. List review requests, mentions and failing checks.
2. Check whether the owner has a commit on today's date; the goal is a daily commit streak. If not, suggest the smallest useful commit and where.
3. For the owner's repos, list open issues and pull requests that need attention.
4. Do not merge, close, delete or push anything. Report only.
5. Add a line to **Agent log**.
