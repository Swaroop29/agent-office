#!/usr/bin/env python3
"""Build docs/dashboard.html from this repo only (git history, agents, skills, schedule).
No Notion data and no personal numbers: safe for a public repo. Run: python3 scripts/build_dashboard.py"""
import json, re, subprocess, pathlib, collections, datetime
R = pathlib.Path(__file__).resolve().parent.parent
def git(*a): return subprocess.run(["git", *a], cwd=R, capture_output=True, text=True).stdout

# commits per day
days = collections.Counter(git("log", "--format=%ad", "--date=short").split())
commits = sorted(days.items())
recent = [l.split("|", 2) for l in git("log", "-8", "--format=%h|%ad|%s", "--date=short").splitlines()]

# files by area
area = collections.Counter()
for f in git("ls-files").splitlines():
    p = f.split("/")
    a = p[0] if len(p) > 1 else "root"
    area[a] += 1
area = dict(area.most_common())

# agents
agents = sorted(p.stem for p in (R/"agents").glob("*.md"))
chat = sorted(p.stem for p in (R/"agents/chat").glob("*.md"))

# schedule
sched = {"cloud": 0, "computer": 0, "chat": len(chat)}
rows = []
for l in (R/"board/schedule.md").read_text().splitlines():
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(c) == 3 and c[0] not in ("Agent", "---") and not c[0].startswith("-"):
        rows.append(c)
        k = "cloud" if c[2].startswith("cloud") else "computer" if c[2].startswith("computer") else None
        if k: sched[k] += 1

# skills in the plugin
skills = []
for d in sorted((R/"plugins/agent-office/skills").iterdir()):
    m = re.search(r'description:\s*"?(.*?)"?\n', (d/"SKILL.md").read_text())
    skills.append({"name": d.name, "desc": m.group(1) if m else ""})

data = dict(updated=datetime.date.today().isoformat(), commits=commits, recent=recent, area=area,
            agents=len(agents), chat=len(chat), sched=sched, schedule=rows, skills=skills,
            total=sum(days.values()), files=sum(area.values()))
tpl = (R/"scripts/dashboard_template.html").read_text()
(R/"docs/dashboard.html").write_text(tpl.replace("/*DATA*/null", json.dumps(data)))
print("wrote docs/dashboard.html", data["total"], "commits,", len(skills), "skills")

# screenshot of docs/dashboard.html for the README (GitHub does not run scripts in a README)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1000, "height": 900}, color_scheme="light")
    pg.goto("file://" + str(R/"docs/dashboard.html")); pg.wait_for_timeout(400)
    pg.screenshot(path=str(R/"docs/dashboard.png"), full_page=True); b.close()
md="""<!-- DASHBOARD:START -->
[![Agent Office dashboard](docs/dashboard.png)](https://htmlpreview.github.io/?https://github.com/Swaroop29/agent-office/blob/main/docs/dashboard.html)

Screenshot of [docs/dashboard.html](docs/dashboard.html) (repo data only). Click it for the live interactive page.
<!-- DASHBOARD:END -->"""
import re
rd=(R/"README.md").read_text()
rd=re.sub(r"<!-- DASHBOARD:START -->.*?<!-- DASHBOARD:END -->",lambda m:md,rd,flags=re.S)
(R/"README.md").write_text(rd)
