"""Regression tests for the sentence splitter, plus the demo."""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "humanizer" / "scripts" / "ai_tell_scan.py"
DEMO = ROOT / "demo" / "run_demo.py"

spec = importlib.util.spec_from_file_location("ai_tell_scan_under_test", SCRIPT)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)


class TestSplitSentences(unittest.TestCase):
    def test_abbreviations_do_not_end_a_sentence(self):
        got = scan.split_sentences("Dr. Smith met Mr. Jones in the U.S. last week. They talked.")
        self.assertEqual(got, ["Dr. Smith met Mr. Jones in the U.S. last week.", "They talked."])

    def test_eg_ie_and_initials(self):
        self.assertEqual(len(scan.split_sentences("Use tools, e.g. a hammer. Then rest.")), 2)
        self.assertEqual(len(scan.split_sentences("J. K. Rowling agreed. Fine.")), 2)

    def test_closing_quote_stays_with_its_sentence(self):
        self.assertEqual(scan.split_sentences('He said "stop." Then he left.'), ['He said "stop."', "Then he left."])

    def test_headings_and_list_items_are_their_own_sentences(self):
        got = scan.split_sentences("# Our results\n\nSales rose 4% in May. Costs fell.\n\n- First point\n- Second point")
        self.assertEqual(got, ["Our results", "Sales rose 4% in May.", "Costs fell.", "First point", "Second point"])

    def test_decimals_and_question_marks(self):
        self.assertEqual(scan.split_sentences("It cost 3.5 million. Really? Yes!"),
                         ["It cost 3.5 million.", "Really?", "Yes!"])

    def test_text_without_terminal_punctuation_is_one_sentence(self):
        self.assertEqual(scan.split_sentences("No terminal punctuation here"), ["No terminal punctuation here"])

    def test_empty_text(self):
        self.assertEqual(scan.split_sentences(""), [])

    def test_abbreviation_no_longer_inflates_the_sentence_count(self):
        text = "Dr. Smith met Mr. Jones. They talked about the U.S. market for an hour. Then they left."
        self.assertEqual(len(scan.split_sentences(text)), 3)


class TestDemo(unittest.TestCase):
    def test_demo_shows_high_then_low(self):
        proc = subprocess.run([sys.executable, "-B", str(DEMO)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("advisory rating: HIGH", proc.stdout)
        self.assertIn("advisory rating: LOW", proc.stdout)


if __name__ == "__main__":
    unittest.main()
