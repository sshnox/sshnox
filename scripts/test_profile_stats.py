import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import profile_stats as stats


class StatsTests(unittest.TestCase):
    @patch("profile_stats.fetch")
    def test_pagination_scope_and_zero_activity(self, fetch):
        fork = dict(fork=True, private=False, stargazers_count=7)
        private = dict(fork=False, private=True, stargazers_count=9)
        public = dict(fork=False, private=False, stargazers_count=2)
        fetch.side_effect = [
            {"public_repos": 101}, [fork] * 99 + [private], [public],
            {"total_count": 18, "incomplete_results": False},
            {"total_count": 0, "incomplete_results": False},
        ]
        data = stats.account_stats("demo")
        self.assertEqual([v for _, v in data], [101, 2, 18, 0])
        self.assertEqual(fetch.call_args_list[2].kwargs["page"], 2)
        for call, state in zip(fetch.call_args_list[-2:], ["merged", "open"]):
            self.assertEqual(set(call.kwargs["q"].split()), {
                "is:pr", "author:demo", "is:public", "-user:demo", "is:" + state,
            })
        svg = ElementTree.fromstring(stats.render(data))
        self.assertIn("Open PRs: 0", svg.findtext("{*}desc"))

    @patch("profile_stats.fetch")
    def test_incomplete_search_stops_publication(self, fetch):
        fetch.side_effect = [{"public_repos": 0}, [], {"incomplete_results": True}]
        with self.assertRaises(RuntimeError):
            stats.account_stats("demo")


if __name__ == "__main__":
    unittest.main()
