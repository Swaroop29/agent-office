#!/usr/bin/env python3
"""Search employers' own public job feeds. Free: no key, no credits, no browser.

Reads the boards in board/company-feeds.json (Greenhouse, Lever, Ashby and
SmartRecruiters), keeps early-career software roles in one country and prints
them newest first. It only reads: it never applies or signs in.

Usage:
    python3 scripts/company_feeds.py --country UK --days 14
    python3 scripts/company_feeds.py --country Poland --place poland --place warsaw
    python3 scripts/company_feeds.py --country Ireland --json
    python3 scripts/company_feeds.py --read LINK [LINK ...]     print the full ads

"years" lists the minimum years of experience the ad mentions ("?" when none was
found; "2 and 5" means two requirements, so read the ad). "flags" are phrases
worth checking. Both come from simple rules, so open the ad before scoring.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CONFIG = Path(__file__).resolve().parent.parent / "board" / "company-feeds.json"

WANTED = re.compile(
    r"software|back[- ]?end|full[- ]?stack|front[- ]?end|developer|platform engineer|cloud engineer|"
    r"site reliability|\bsre\b|devops|infrastructure engineer|product engineer|\bai (?:applied )?engineer|"
    r"forward deployed engineer|\bsde\b|graduate.*engineer|engineer.*graduate|java engineer|python engineer", re.I)
UNWANTED = re.compile(
    r"\b(senior|sr|staff|principal|lead|head|director|manager|architect|vp|expert|distinguished|"
    r"intern|internship|working student|werkstudent|apprentice|trainee manager|"
    r"sales|account|recruiter|business developer|development representative|"
    r"iii|iv|l5|l6)\b", re.I)
FLAGS = {
    "no sponsorship": r"(unable|not able|cannot|can't|do not|don't|not|won't|will not)( be able)?( to)?( currently)?( offer| provide)? (visa )?sponsor",
    "sponsorship mentioned": r"visa sponsor|sponsor (a |your )?visa|relocation (support|assistance|package)",
    "right to work needed": r"(must|need to) (already )?have (the |a valid )?(right to work|work permit|work authori[sz]ation)",
    "clearance": r"security clearance|sc clear|dv clear",
    "current student or graduation year": r"graduating (in|between)|expected graduation|currently enrolled|penultimate|final[- ]year student",
}
NUMBERS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "ten": 10}
YEARS = re.compile(r"\b(\d{1,2}|" + "|".join(NUMBERS) + r")\s*(?:\+|plus)?\s*(?:(?:-|–|to)\s*\d{1,2}\s*\+?\s*)?(?:years?|yrs?)\b(?!\s*(?:old|ago|of age))", re.I)


def fetch(url: str):
    """Return parsed JSON. Waits and retries when a feed is busy."""
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "agent-office-job-search"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or attempt == 3:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 3:
                raise
        time.sleep(3 * (attempt + 1))


def text_of(markup: str) -> str:
    plain = re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(markup or "")))
    return re.sub(r"\s+", " ", plain).strip()


def read_board(system: str, board: str) -> list[dict]:
    b = urllib.parse.quote(board, safe="")
    if system == "greenhouse":
        data = fetch(f"https://boards-api.greenhouse.io/v1/boards/{b}/jobs?content=true")
        return [dict(title=j["title"], location=" / ".join(dict.fromkeys(
                        [(j.get("location") or {}).get("name") or ""] + [o.get("location") or o.get("name") or "" for o in j.get("offices") or []])),
                     posted=(j.get("first_published") or j.get("updated_at") or "")[:10],
                     link=j["absolute_url"], text=text_of(j.get("content"))) for j in data["jobs"]]
    if system in ("lever", "lever-eu"):
        host = "api.eu.lever.co" if system == "lever-eu" else "api.lever.co"
        out = []
        for j in fetch(f"https://{host}/v0/postings/{b}?mode=json"):
            c = j.get("categories") or {}
            places = c.get("allLocations") or [c.get("location") or ""]
            body = " ".join([j.get("descriptionPlain") or "", j.get("additionalPlain") or ""] +
                            [f"{x.get('text', '')} {x.get('content', '')}" for x in j.get("lists") or []])
            out.append(dict(title=j["text"], location=" / ".join(places + ([f"cc-{j['country']}"] if j.get("country") else [])),
                            posted=dt.datetime.fromtimestamp(j["createdAt"] / 1000, dt.timezone.utc).date().isoformat(),
                            link=j["hostedUrl"], text=text_of(body)))
        return out
    if system == "ashby":
        data = fetch(f"https://api.ashbyhq.com/posting-api/job-board/{b}")
        return [dict(title=j["title"], location=" / ".join([j.get("location") or ""] +
                        [s.get("location") or "" for s in j.get("secondaryLocations") or []] +
                        [((j.get("address") or {}).get("postalAddress") or {}).get("addressCountry") or ""]),
                     posted=(j.get("publishedAt") or "")[:10], link=j["jobUrl"],
                     text=text_of(j.get("descriptionPlain"))) for j in data["jobs"] if j.get("isListed", True)]
    if system == "smartrecruiters":
        out, offset = [], 0
        while True:
            data = fetch(f"https://api.smartrecruiters.com/v1/companies/{b}/postings?limit=100&offset={offset}")
            for j in data["content"]:
                out.append(dict(title=j["name"], location=(j.get("location") or {}).get("fullLocation") or "",
                                posted=(j.get("releasedDate") or "")[:10],
                                link=f"https://jobs.smartrecruiters.com/{b}/{j['id']}", text=None, detail=j["ref"]))
            offset += 100
            if offset >= data["totalFound"] or not data["content"]:
                return out
    raise ValueError(f"unknown system: {system}")


def in_place(location: str, places: list[str]) -> bool:
    return any(re.search(rf"(?<!\w){re.escape(p)}(?!\w)", location, re.I) for p in places)


def wanted_title(title: str) -> bool:
    return bool(WANTED.search(title)) and not UNWANTED.search(title)


def years_asked(text: str) -> list[int]:
    """Every minimum number of years mentioned next to 'experience', lowest first."""
    found = []
    for m in YEARS.finditer(text):
        around = text[max(0, m.start() - 60): m.end() + 80].lower()
        number = NUMBERS.get(m.group(1).lower()) or int(m.group(1))
        if "experience" in around and number <= 15:
            found.append(number)
    return sorted(set(found))


def flags_in(text: str) -> list[str]:
    hits = [name for name, pattern in FLAGS.items() if re.search(pattern, text, re.I)]
    if "no sponsorship" in hits and "sponsorship mentioned" in hits:
        hits.remove("sponsorship mentioned")
    return hits


def detail_text(url: str) -> str:
    sections = ((fetch(url).get("jobAd") or {}).get("sections") or {}).values()
    return text_of(" ".join(s.get("text") or "" for s in sections if isinstance(s, dict)))


def search(boards: dict, places: list[str], since: str, max_years: int):
    jobs, failed = [], []

    def one(item):
        company, (system, board) = item
        try:
            kept = []
            for j in read_board(system, board):
                if not (wanted_title(j["title"]) and in_place(j["location"], places) and j["posted"] >= since):
                    continue
                if j["text"] is None:
                    j["text"] = detail_text(j["detail"])
                j.pop("detail", None)
                body = j.pop("text")
                j.update(company=company, years=years_asked(body), flags=flags_in(body))
                if not j["years"] or j["years"][0] <= max_years:
                    kept.append(j)
            return company, kept, None
        except Exception as e:  # one broken board must not stop the search
            return company, [], f"{type(e).__name__}: {e}"

    with cf.ThreadPoolExecutor(6) as pool:
        for company, kept, error in pool.map(one, boards.items()):
            jobs += kept
            if error:
                failed.append(f"{company} ({error})")
    jobs.sort(key=lambda j: j["posted"], reverse=True)
    return jobs, failed


def read_ads(boards: dict, links: list[str]) -> list[dict]:
    """Full ads for links printed by a search. Each job has text, or error when it is gone."""
    left, found = set(links), {}

    def one(item):
        company, (system, board) = item
        try:
            hits = [dict(j, company=company) for j in read_board(system, board) if j["link"] in left]
            for j in hits:
                if j["text"] is None:
                    j["text"] = detail_text(j["detail"])
            return hits
        except Exception:  # reported below as not found
            return []

    with cf.ThreadPoolExecutor(6) as pool:
        for hits in pool.map(one, boards.items()):
            for j in hits:
                found[j["link"]] = j
    return [found.get(link) or {"link": link, "error": "not in any feed: closed, or its board could not be read"} for link in links]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--country")
    ap.add_argument("--read", nargs="+", metavar="LINK", help="print the full ad for these links")
    ap.add_argument("--place", action="append", help="place name to match; needed for a country not in the config")
    ap.add_argument("--days", type=int, default=30, help="posted within this many days (default 30)")
    ap.add_argument("--max-years", type=int, default=3, help="drop ads whose lowest requirement is above this (default 3)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    config = json.loads(CONFIG.read_text())
    if a.read:
        for j in read_ads(config["boards"], a.read):
            print(f"=== {j['link']}")
            print(j.get("error") or f"{j['company']} | {j['title']} | {j['location']} | posted {j['posted']}\n{j['text']}")
        return
    if not a.country:
        ap.error("--country or --read is needed")
    places = a.place or config["places"].get(a.country)
    if not places:
        sys.exit(f"no places set for {a.country}: pass --place, or add it to {CONFIG.name}")
    since = (dt.date.today() - dt.timedelta(days=a.days)).isoformat()
    jobs, failed = search(config["boards"], places, since, a.max_years)

    if a.json:
        print(json.dumps({"country": a.country, "since": since, "jobs": jobs, "failed": failed}, indent=1, ensure_ascii=False))
    else:
        print(f"{a.country}: {len(jobs)} roles since {since} from {len(config['boards']) - len(failed)} of {len(config['boards'])} boards")
        for j in jobs:
            years = " and ".join(map(str, j["years"])) or "?"
            print(f"- {j['posted']} | {j['company']} | {j['title']} | {j['location'][:70]} | years {years} | {', '.join(j['flags']) or '-'} | {j['link']}")
        for f in failed:
            print("not read:", f)
    if len(failed) == len(config["boards"]):
        sys.exit("no board could be read: check that this workspace may reach the feed sites")


if __name__ == "__main__":
    main()
