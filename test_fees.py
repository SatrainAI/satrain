# SPDX-License-Identifier: Apache-2.0
import subprocess
import sys
from pathlib import Path
import unittest

from fees import EXAMPLE, ITEMS, read, review


class FeeTests(unittest.TestCase):
    def test_example(self):
        r = review(EXAMPLE)
        self.assertEqual(r["known_subtotals"], {"USD": "200.00", "EUR": "32.00"})
        self.assertEqual(r["unknown"], ["service", "return", "other"])
        self.assertFalse(r["binding_quote"] or r["converted"])

    def test_money(self):
        r = review({"document":"USD 0.10", "translation":"USD 0.20", "service":"included"})
        self.assertEqual(r["known_subtotals"], {"USD":"0.30"})
        self.assertEqual(r["included"], ["service"])
        self.assertIn("return", r["unknown"])

    def test_no_guessing(self):
        r = review({"document":"unknown"})
        self.assertEqual(len(r["unknown"]), len(ITEMS))
        self.assertFalse(r["known_subtotals"])
        self.assertEqual(review({"document":"EUR 0"})["known_subtotals"], {"EUR":"0.00"})

    def test_arabic_numerals(self):
        r = review({"document":"USD ١٠٠", "translation":"USD ٢٠٫٥٠", "outbound":"USD ۵۵"})
        self.assertEqual(r["known_subtotals"], {"USD":"175.50"})
        for value in ("USD ١٬٠٠٠", "EUR ٤٫٩٩٩", "USD 12345678901"):
            with self.assertRaises(ValueError):
                review({"document":value})

    def test_input_rejection(self):
        for raw in (b'{}', b'[]', b'{"name":"fiction"}', b'{"service":"included"}',
                    b'{"outbound":"USD 55","outbound":"USD 55"}',
                    br'{"return":"EUR 9","ret\u0075rn":"not_needed"}',
                    b'{"copies": {"total": 12}}', b"x"*2049):
            with self.subTest(raw=raw[:12]), self.assertRaises(ValueError):
                review(read(raw))

    def test_amount_rejection(self):
        for v in ("$5", "EUR 1.231", "EUR 1,000", "USD -4", "USD 1e4", "USD NaN", "AAA 1", "USD 01", None, True, 5):
            with self.subTest(v=v), self.assertRaises(ValueError):
                review({"outbound":v})

    def test_cli_withholds_raw_data(self):
        p = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("fees.py")), "--stdin"],
                           input=b'{"name":"test-marker-only"}', capture_output=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertNotIn(b"test-marker-only", p.stdout+p.stderr)


if __name__ == "__main__":
    unittest.main()
