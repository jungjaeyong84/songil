import unittest
from dataclasses import replace
from viewport import base, clock, cycle, next_page, oscillating, popup, same


class ViewTest(unittest.TestCase):
    def test_clock(self):
        self.assertTrue(same(base, clock))

    def test_row(self):
        self.assertFalse(same(base, next_page))

    def test_popup(self):
        self.assertFalse(same(base, popup))

    def test_patch(self):
        gray = bytearray(base.gray)
        gray[1490:1496] = bytes(6)
        self.assertFalse(same(base, replace(base, gray=bytes(gray))))

    def test_round_trip(self):
        self.assertTrue(oscillating(cycle))
        self.assertFalse(oscillating(cycle[:-1]))
        self.assertFalse(oscillating(cycle[:-1] + [(next_page, "down")]))
