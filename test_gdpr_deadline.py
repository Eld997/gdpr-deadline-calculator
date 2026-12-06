# -*- coding: utf-8 -*-
"""Tests based on the worked examples in EDPB Guidelines 01/2022 (paras 160-161)."""
import unittest
from datetime import date

from gdpr_deadline import add_months, deadlines, orthodox_easter


class TestDeadlines(unittest.TestCase):

    def test_edpb_example_32_same_day_next_month(self):
        # Request on 5 March -> deadline 5 April.
        self.assertEqual(add_months(date(2026, 3, 5), 1), date(2026, 4, 5))

    def test_edpb_example_33_last_day_of_shorter_month(self):
        # Request on 31 August -> deadline 30 September.
        self.assertEqual(add_months(date(2026, 8, 31), 1), date(2026, 9, 30))

    def test_february_leap_year(self):
        self.assertEqual(add_months(date(2028, 1, 31), 1), date(2028, 2, 29))

    def test_weekend_moves_to_next_working_day(self):
        # 5 April 2026 is a Sunday -> Monday 6 April.
        self.assertEqual(deadlines(date(2026, 3, 5))["standard"], date(2026, 4, 6))

    def test_public_holiday_moves_to_next_working_day(self):
        # 6 January 2027 (Epiphany) -> Thursday 7 January.
        self.assertEqual(deadlines(date(2026, 12, 6))["standard"], date(2027, 1, 7))

    def test_extension_is_two_further_months(self):
        self.assertEqual(deadlines(date(2026, 8, 31))["extended"], date(2026, 11, 30))

    def test_orthodox_easter(self):
        self.assertEqual(orthodox_easter(2026), date(2026, 4, 12))
        self.assertEqual(orthodox_easter(2027), date(2027, 5, 2))


if __name__ == "__main__":
    unittest.main()
