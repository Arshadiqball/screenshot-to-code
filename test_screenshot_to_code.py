import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import screenshot_to_code as m
class T(unittest.TestCase):
    def test_html(self):
        page = m.render("heading: Hello\nbutton: Start")
        self.assertIn("<h1>Hello</h1>", page)
        self.assertIn("<button>Start</button>", page)
    def test_escape(self):
        self.assertIn("&lt;b&gt;", m.render("text: <b>"))
    def test_bad_kind(self):
        with self.assertRaises(ValueError):
            m.render("image: cat")
