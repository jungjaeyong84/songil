import unittest
from dataclasses import replace

from replay import SCENES, Frame, Order, first, judge, second, start, yesterday


class ReplayTest(unittest.TestCase):
    def test_verified(self):
        result = judge(*SCENES["ok"])
        self.assertEqual((result.closed, result.moved, result.answer), (1, 1, "아메리카노"))

    def test_sheet_is_not_a_scroll(self):
        result = judge(*SCENES["stuck"])
        self.assertEqual((result.closed, result.moved, result.answer), (1, 0, ""))

    def test_same_menu_on_wrong_day(self):
        self.assertFalse(judge(*SCENES["changed"]).answer)

    def test_modal_invalidates_previous_move(self):
        self.assertEqual(judge(*SCENES["popup"]).moved, 0)

    def test_no_guess_after_limit(self):
        result = judge(*SCENES["limit"])
        self.assertIn("429", result.reason)
        self.assertFalse(result.answer)

    def test_ambiguous(self):
        frame = Frame(second.rows + ((Order("어제", "라테"), 90),))
        self.assertFalse(judge(start, first, frame, frame).answer)

    def test_cancelled(self):
        frame = Frame(((replace(yesterday, status="취소"), 72),))
        self.assertFalse(judge(start, first, second, frame).answer)

    def test_still_covered(self):
        self.assertEqual(judge(start, start, second, second).closed, 0)
