import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_data import expand, validate  # noqa: E402


def good(**over):
    show = {"slug": "demo", "title": "Demo", "episodes": 10, "filler": [[3, 4]], "mixed": [[7, 7]],
            "basis": "Fictional data for tests.", "updated": "2026-12-18"}
    show.update(over)
    return show


class ValidateTests(unittest.TestCase):
    def test_good_is_valid(self):
        self.assertEqual(validate(good(), "demo"), [])

    def test_optional_lists(self):
        show = good()
        del show["filler"], show["mixed"]
        self.assertEqual(validate(show, "demo"), [])

    def bad(self, expected_fragment, **over):
        errs = validate(good(**over), "demo")
        self.assertTrue(any(expected_fragment in e for e in errs), errs)

    def test_problems_are_caught(self):
        self.bad("match the file name", slug="other")
        self.bad("'slug'", slug="Bad Slug")
        self.bad("'title'", title=" ")
        self.bad("'episodes'", episodes=0)
        self.bad("'episodes'", episodes=True)
        self.bad("<= episodes", filler=[[8, 11]])
        self.bad("<= episodes", filler=[[0, 2]])
        self.bad("<= episodes", filler=[[5, 4]])
        self.bad("overlaps", filler=[[3, 5], [5, 6]])
        self.bad("overlaps", filler=[[6, 7], [1, 2]])
        self.bad("pair of integers", filler=[[1]])
        self.bad("pair of integers", filler=[["a", "b"]])
        self.bad("list of", filler="3-4")
        self.bad("both", filler=[[6, 8]])
        self.bad("'basis'", basis="x")
        self.bad("'updated'", updated="yesterday")

    def test_not_an_object(self):
        self.assertTrue(validate([1, 2], "demo"))


class ExpandTests(unittest.TestCase):
    def test_expand(self):
        eps = expand(good())
        self.assertEqual(len(eps), 10)
        self.assertEqual([e["n"] for e in eps], list(range(1, 11)))
        kinds = {e["n"]: e["t"] for e in eps}
        self.assertEqual((kinds[1], kinds[3], kinds[4], kinds[7], kinds[10]),
                         ("canon", "filler", "filler", "mixed", "canon"))


class RepoDataTests(unittest.TestCase):
    def test_all_shipped_files_valid(self):
        for folder in ("shows", "examples"):
            for path in (ROOT / "data-src" / folder).glob("*.json"):
                show = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(validate(show, path.stem), [], path.name)


if __name__ == "__main__":
    unittest.main()
