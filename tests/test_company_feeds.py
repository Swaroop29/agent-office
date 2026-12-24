"""Run with: python3 -m unittest discover tests"""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import company_feeds as feeds  # noqa: E402

CONFIG = json.loads((ROOT / "board" / "company-feeds.json").read_text())


class Filters(unittest.TestCase):
    def test_titles_kept(self):
        for t in ["Software Engineer", "Junior Backend Engineer - Marketing Core Technology", "Full-Stack Engineer",
                  "Graduate Engineer", "Site Reliability Engineer", "AI Applied Engineer (Junior)", "Software Engineer II"]:
            self.assertTrue(feeds.wanted_title(t), t)

    def test_titles_dropped(self):
        for t in ["Senior Software Engineer", "Staff Backend Engineer", "Software Engineering Manager", "Lead Developer",
                  "Software Engineer Intern", "Account Executive", "Sales Development Representative", "Civil Engineer"]:
            self.assertFalse(feeds.wanted_title(t), t)

    def test_places(self):
        self.assertTrue(feeds.in_place("Berlin, BE, Germany", CONFIG["places"]["Germany"]))
        self.assertTrue(feeds.in_place("Solna / cc-SE", CONFIG["places"]["Sweden"]))
        self.assertFalse(feeds.in_place("Wilmington, DE, United States", CONFIG["places"]["Germany"]))
        self.assertFalse(feeds.in_place("Kyiv, Ukraine", CONFIG["places"]["UK"]))
        self.assertFalse(feeds.in_place("Indianapolis, Indiana", CONFIG["places"]["India"]))

    def test_years(self):
        self.assertEqual(feeds.years_asked("You have 1-4 years of relevant experience"), [1])
        self.assertEqual(feeds.years_asked("at least 5 years of engineering experience, and 2 years experience in safety"), [2, 5])
        self.assertEqual(feeds.years_asked("Three years of experience with Java"), [3])
        self.assertEqual(feeds.years_asked("We are 10 years old and growing"), [])

    def test_flags(self):
        self.assertEqual(feeds.flags_in("We are unable to sponsor visas for this role"), ["no sponsorship"])
        self.assertEqual(feeds.flags_in("We offer visa sponsorship"), ["sponsorship mentioned"])


class Search(unittest.TestCase):
    def test_broken_board_does_not_stop_the_search(self):
        def fake(url):
            if "bad" in url:
                raise OSError("down")
            return {"jobs": [
                {"title": "Software Engineer", "location": {"name": "London"}, "first_published": "2026-12-20T00:00:00Z",
                 "absolute_url": "https://example.com/1", "content": "&lt;p&gt;2+ years of experience&lt;/p&gt;"},
                {"title": "Backend Engineer", "location": {"name": "London"}, "first_published": "2026-12-21T00:00:00Z",
                 "absolute_url": "https://example.com/2", "content": "6+ years of experience"},
                {"title": "Software Engineer", "location": {"name": "London"}, "first_published": "2026-01-01T00:00:00Z",
                 "absolute_url": "https://example.com/3", "content": ""}]}
        with mock.patch.object(feeds, "fetch", fake):
            jobs, failed = feeds.search({"Good": ["greenhouse", "good"], "Bad": ["greenhouse", "bad"]},
                                        ["london"], "2026-12-01", 3)
        self.assertEqual([j["link"] for j in jobs], ["https://example.com/1"])
        self.assertEqual(jobs[0]["years"], [2])
        self.assertEqual(len(failed), 1)

    def test_read_ads(self):
        data = {"jobs": [{"title": "Software Engineer", "location": {"name": "London"}, "first_published": "2026-12-20",
                          "absolute_url": "https://example.com/1", "content": "&lt;p&gt;Hello&lt;/p&gt;"}]}
        with mock.patch.object(feeds, "fetch", lambda url: data):
            got = feeds.read_ads({"Good": ["greenhouse", "good"]}, ["https://example.com/1", "https://example.com/gone"])
        self.assertEqual(got[0]["text"], "Hello")
        self.assertIn("error", got[1])

    def test_config_uses_known_systems(self):
        for company, (system, board) in CONFIG["boards"].items():
            self.assertIn(system, {"greenhouse", "lever", "lever-eu", "ashby", "smartrecruiters"}, company)
            self.assertTrue(board, company)


if __name__ == "__main__":
    unittest.main()
