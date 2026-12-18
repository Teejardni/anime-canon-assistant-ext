import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
from build_data import parse_episodes, parse_title  # noqa: E402

HTML = """<html><body><h1>Test Show Filler List</h1><table class="EpisodeList"><tbody>
<tr class="odd manga_canon"><td class="Number">1</td><td class="Title"><a>Start</a></td><td class="Type">Manga Canon</td></tr>
<tr class="even filler"><td class="Number">2</td><td class="Title"><a>Beach</a></td><td class="Type">Filler</td></tr>
<tr class="odd mixed"><td class="Number">3</td><td class="Title"><a>Mix</a></td><td class="Type">Mixed Canon/Filler</td></tr>
<tr class="even anime_canon"><td class="Number">4</td><td class="Title"><a>Anime</a></td><td class="Type">Anime Canon</td></tr>
<tr><td>junk</td></tr></tbody></table></body></html>"""


class ParseTests(unittest.TestCase):
    def test_episodes(self):
        eps = parse_episodes(HTML)
        self.assertEqual([(e["n"], e["t"]) for e in eps],
                         [(1, "manga"), (2, "filler"), (3, "mixed"), (4, "anime")])
        self.assertEqual(eps[0]["title"], "Start")

    def test_title(self):
        self.assertEqual(parse_title(HTML, "x"), "Test Show")
        self.assertEqual(parse_title("<html></html>", "dragon-ball-z"), "Dragon Ball Z")


if __name__ == "__main__":
    unittest.main()
