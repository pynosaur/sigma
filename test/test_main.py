#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.stats import (
    format_value,
    parse_numbers,
    percentile,
    summarize,
)


class TestSigma(unittest.TestCase):

    def test_parse_numbers(self):
        self.assertEqual(parse_numbers(["1", "-2.5", "1e3"]), [1.0, -2.5, 1000.0])

    def test_parse_rejects_text_and_non_finite(self):
        for token in ("abc", "nan", "inf", "1,5"):
            with self.assertRaises(ValueError, msg=token):
                parse_numbers(["1", token])

    def test_summary_of_known_values(self):
        stats = dict(summarize([2, 4, 4, 4, 5, 5, 7, 9]))
        self.assertEqual(stats["count"], 8)
        self.assertEqual(stats["sum"], 40)
        self.assertEqual(stats["min"], 2)
        self.assertEqual(stats["max"], 9)
        self.assertEqual(stats["mean"], 5)
        self.assertEqual(stats["median"], 4.5)
        self.assertAlmostEqual(stats["stdev"], 2.13809, places=5)

    def test_single_value(self):
        stats = dict(summarize([7.0]))
        self.assertEqual(stats["stdev"], 0.0)
        self.assertEqual(stats["median"], 7.0)
        self.assertEqual(stats["p99"], 7.0)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            summarize([])

    def test_percentiles_interpolate(self):
        ordered = [float(n) for n in range(1, 101)]
        self.assertAlmostEqual(percentile(ordered, 0), 1.0)
        self.assertAlmostEqual(percentile(ordered, 50), 50.5)
        self.assertAlmostEqual(percentile(ordered, 95), 95.05)
        self.assertAlmostEqual(percentile(ordered, 100), 100.0)

    def test_order_does_not_matter(self):
        self.assertEqual(summarize([3, 1, 2]), summarize([1, 2, 3]))

    def test_format_value(self):
        self.assertEqual(format_value(5.0), "5")
        self.assertEqual(format_value(-3.0), "-3")
        self.assertEqual(format_value(2.138089935), "2.13809")
        self.assertEqual(format_value(0.5), "0.5")


if __name__ == "__main__":
    unittest.main()
