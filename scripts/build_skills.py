#!/usr/bin/env python3
"""Build the installable skills from template/.

template/ is the single source of truth. This script turns every agent file in
template/agents/ into a skill in the open SKILL.md format (read by Claude,
Codex, Gemini CLI, GitHub Copilot, Cursor, OpenCode and many other agents):

    plugins/agent-office/skills/office-<agent>/SKILL.md   the agent's instructions
    plugins/agent-office/skills/office-<agent>/RULES.md   copy of template/AGENTS.md

Plus two extra skills:
    office-rules   the shared rules on their own
    office-setup   the setup guide, with the board, schedule and profile templates

Every skill folder is self-contained, so it works when copied on its own.

Usage:
    python3 scripts/build_skills.py          rebuild the skills
    python3 scripts/build_skills.py --check  exit 1 if the skills are out of date
"""
from __future__ import annotations

import filecmp
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "template"
OUT = ROOT / "plugins" / "agent-office" / "skills"

# Agent file (relative to template/agents) -> (skill name, description).
# The description tells an AI agent when to use the skill, so keep it concrete.
AGENTS = {
    "manager.md": ("office-manager",
        "Agent Office manager: tidies the Notion job board and posts the daily stand-up. Use when asked to run the manager, the stand-up or the morning brief for Agent Office."),
    "jobs-hunter.md": ("office-jobs-hunter",
        "Agent Office job hunter for one country (the prompt names COUNTRY): finds and scores roles that match the person, checks visa sponsorship where needed and saves them to the Notion board. Never applies. Use when asked to hunt jobs in a country."),
    "jobs-india-hunter.md": ("office-jobs-india-hunter",
        "Agent Office job hunter for India (no visa needed): finds and scores roles and saves them to the Notion board. Never applies. Use when asked to hunt jobs in India."),
    "startup-hunter.md": ("office-startup-hunter",
        "Agent Office startup hunter: finds roles at startups in the target countries and saves them to the Notion board. Use when asked to look for startup jobs."),
    "jobs-applier.md": ("office-jobs-applier",
        "Agent Office job applier for one country (the prompt names COUNTRY): applies in the owner's browser to roles marked Ready on the Notion board, following the referral-first rule, and reports honestly. Use when asked to apply to jobs in a country."),
    "jobs-india-applier.md": ("office-jobs-india-applier",
        "Agent Office job applier for India: applies in the owner's browser to India roles marked Ready on the Notion board, following the referral-first rule. Use when asked to apply to jobs in India."),
    "referral.md": ("office-referral",
        "Agent Office referral agent: finds the owner's connections at companies with Ready roles and drafts referral messages for approval in Notion. Use when asked to find referrals or draft referral messages."),
    "inbox-watch.md": ("office-inbox-watch",
        "Agent Office inbox watch: reads Gmail (read-only) for application updates, interviews and rejections, keeps the Notion job board in step and mines job-alert emails. Use when asked to check the inbox for job-search activity."),
    "channel-scanner.md": ("office-channel-scanner",
        "Agent Office channel scanner: reads public job channels (for example Telegram) and adds new openings to the Notion job board. Use when asked to scan job channels."),
    "interview-prep.md": ("office-interview-prep",
        "Agent Office interview prep: when an interview is on the calendar, researches the company and role and writes a prep page. Use when asked to prepare for an interview."),
    "personal-assistant.md": ("office-personal-assistant",
        "Agent Office personal assistant: manages the owner's to-dos and calendar. Use when asked to run the Agent Office personal assistant."),
    "closing-session.md": ("office-closing-session",
        "Agent Office closing session: end-of-day review of what got done, pending stand-up items and tomorrow's plan. Use when the owner says 'closing session'."),
    "scholarships.md": ("office-scholarships",
        "Agent Office scholarships agent: finds free, fully funded Masters and PhD scholarships and saves them to Notion. Use when asked to look for scholarships."),
    "phd-research.md": ("office-phd-research",
        "Agent Office PhD research agent: finds funded PhD openings and supervisors that fit the owner and saves them to Notion. Use when asked about PhD openings."),
    "company-programs.md": ("office-company-programs",
        "Agent Office company programs agent: tracks programmes and workshops run by the target companies. Use when asked to look for company programmes or workshops."),
    "events-hackathons.md": ("office-events-hackathons",
        "Agent Office events and hackathons agent: finds relevant events and hackathons and applies where free. Use when asked to find events or hackathons."),
    "github.md": ("office-github",
        "Agent Office GitHub agent: checks the owner's GitHub notifications, reviews, issues and CI and reports what needs action. Use when asked to run the GitHub check."),
    "chat/mentor.md": ("office-mentor",
        "Agent Office mentor (chat): long-term career and growth mentor for decisions, ideas, problems and weekly check-ins. Not a therapist. Use when the owner wants a mentor or to talk something through."),
    "chat/code-brushup.md": ("office-code-brushup",
        "Agent Office code brush-up (chat): short practice sessions on OOP and data structures in Java and Python, hints before answers. Use when the owner wants coding practice."),
    "chat/open-source.md": ("office-open-source",
        "Agent Office open source helper (chat): finds good first issues that match the owner's skills and helps with contributions. Use when the owner wants to contribute to open source."),
    "chat/personal-projects.md": ("office-personal-projects",
        "Agent Office personal projects helper (chat): scoping, architecture, code review, tests and READMEs for the owner's projects. Use when the owner wants help with a personal project."),
    "chat/system-design.md": ("office-system-design",
        "Agent Office HLD and LLD system design coach (chat): architecture, object-oriented design, design patterns, mock interviews, verbal recall and hands-on builds, with separate progress tracked in Notion. Use for system design study or practice."),
}

ADAPTER = """> **Agent Office skill.** Before acting, read `RULES.md` in this skill's folder: it holds the shared rules every Agent Office agent follows. Where the text below says:
> - `AGENTS.md`: use `RULES.md` in this folder.
> - `profile/PROFILE.md` or `profile/RESUME_AND_PORTFOLIO.md`: use that file in the owner's own Agent Office repo if one is open; otherwise use the owner's private Notion page "Profile".
> - another agent file such as `jobs-hunter.md`: use the matching `office-...` skill (for example `office-jobs-hunter`).
> - `board/...`: see the `office-setup` skill.
>
> State lives in the owner's Notion workspace (page "AI Agent Office"). If it does not exist yet, run the `office-setup` skill first.

"""


def frontmatter(name: str, description: str) -> str:
    desc = description.replace('"', "'")
    return f'---\nname: {name}\ndescription: "{desc}"\n---\n\n'


def plugin_text(text: str) -> str:
    """Drop steps that run repo scripts: the installed plugin ships no code."""
    text = re.sub(r"## Company feeds.*?(?=^## )", "", text, flags=re.S | re.M)
    text = text.replace("the company feeds, web search", "web search")
    return text


def build(out: Path) -> None:
    rules = (TEMPLATE / "AGENTS.md").read_text()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    names = set()
    for rel, (name, desc) in AGENTS.items():
        src = TEMPLATE / "agents" / rel
        if not src.exists():
            sys.exit(f"missing agent file: {src}")
        assert name not in names, name
        names.add(name)
        d = out / name
        d.mkdir()
        (d / "SKILL.md").write_text(frontmatter(name, desc) + ADAPTER + plugin_text(src.read_text()))
        (d / "RULES.md").write_text(rules)

    # Any agent file not listed above is a mistake: fail loudly so it gets a skill.
    listed = {(TEMPLATE / "agents" / r).resolve() for r in AGENTS}
    for f in (TEMPLATE / "agents").rglob("*.md"):
        if f.resolve() not in listed:
            sys.exit(f"agent file has no skill entry in AGENTS: {f.relative_to(ROOT)}")

    # office-rules: the shared rules as a skill of their own.
    d = out / "office-rules"
    d.mkdir()
    (d / "SKILL.md").write_text(frontmatter(
        "office-rules",
        "Shared rules for every Agent Office agent: Notion state, referral-first, fit scoring, board hygiene, safety and reporting. Load before running any office-* skill, or when asked about Agent Office rules.",
    ) + rules)

    # office-setup: the setup guide plus the files it refers to.
    d = out / "office-setup"
    (d / "board").mkdir(parents=True)
    (d / "profile").mkdir()
    # SETUP_SKILL.md is self-contained: an installed skill must not load
    # instructions from the web.
    setup = (TEMPLATE / "SETUP_SKILL.md").read_text()
    (d / "SKILL.md").write_text(frontmatter(
        "office-setup",
        "Set up Agent Office: create the Notion board (AI Agent Office page, Job openings, Connections and the other tables), the private Profile page, connectors and schedules. Use when installing Agent Office or when an office-* skill reports a missing Notion page or table.",
    ) + setup)
    (d / "RULES.md").write_text(rules)
    for f in (TEMPLATE / "board").glob("*.md"):
        shutil.copy(f, d / "board" / f.name)
    for f in (TEMPLATE / "profile").glob("*.md"):
        shutil.copy(f, d / "profile" / f.name)


def same_tree(a: Path, b: Path) -> bool:
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.funny_files:
        return False
    _, mismatch, errors = filecmp.cmpfiles(a, b, cmp.common_files, shallow=False)
    if mismatch or errors:
        return False
    return all(same_tree(a / s, b / s) for s in cmp.common_dirs)


def main() -> None:
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp) / "skills"
            build(fresh)
            if not OUT.exists() or not same_tree(fresh, OUT):
                sys.exit("skills are out of date: run python3 scripts/build_skills.py")
        print("skills are up to date")
        return
    build(OUT)
    print(f"built {len(list(OUT.iterdir()))} skills in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
