import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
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

    @patch.dict("os.environ", {"GITHUB_REPOSITORY_OWNER": "demo"})
    @patch("profile_stats.account_stats")
    def test_both_themes_export_the_same_snapshot_once(self, account_stats):
        account_stats.return_value = (
            ("Public repos", 4), ("Stars & <public>", 12),
            ("Merged PRs", 2), ("Open PRs", 0),
        )
        with TemporaryDirectory() as directory:
            output = Path(directory) / "dist"
            with patch("profile_stats.Path", return_value=output):
                stats.main()
            dark = (output / "github-stats.svg").read_text(encoding="utf-8")
            light = (output / "github-stats-light.svg").read_text(encoding="utf-8")
        account_stats.assert_called_once_with("demo")
        self.assertNotEqual(dark, light)
        for content in (dark, light):
            svg = ElementTree.fromstring(content)
            self.assertIn("Stars & <public>: 12", svg.findtext("{*}desc"))
            self.assertIn("Open PRs: 0", svg.findtext("{*}desc"))
            self.assertIn("Stars & <public>", [node.text for node in svg.findall(".//{*}text")])

    @patch.dict("os.environ", {"GITHUB_REPOSITORY_OWNER": "demo"})
    @patch("profile_stats.account_stats", side_effect=RuntimeError("Incomplete results"))
    def test_failed_fetch_preserves_both_previous_exports(self, account_stats):
        with TemporaryDirectory() as directory:
            output = Path(directory)
            files = [output / "github-stats.svg", output / "github-stats-light.svg"]
            for file in files:
                file.write_text("previous snapshot", encoding="utf-8")
            with patch("profile_stats.Path", return_value=output):
                with self.assertRaises(RuntimeError):
                    stats.main()
            for file in files:
                self.assertEqual(file.read_text(encoding="utf-8"), "previous snapshot")


if __name__ == "__main__":
    unittest.main()

