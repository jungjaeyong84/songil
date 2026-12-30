"""Why three swipes can fit in a run, or leave no room for an answer."""
import unittest


def replay(events):
    """A conditional scroll is a verified local continuation, with no new call."""
    calls = 0
    answered = False
    for event in events:
        if event == "continue":
            continue
        if event not in ("route", "sheet", "scroll", "answer", "verify", "429"):
            raise ValueError(event)
        if event == "verify" and not answered:
            return calls, "unfinished"
        if calls >= (5 if answered and event in ("verify", "429") else 4):
            return calls, "budget"
        calls += 1
        answered = event == "answer"
        if event == "429":
            return calls, "rate limit"
        if event == "verify":
            return calls, "verified"
    return calls, "unfinished"


class BudgetTests(unittest.TestCase):
    def test_build_247_first_and_third_runs(self):
        events = ["route", "sheet", "scroll", "scroll", "continue", "answer"]
        self.assertEqual(replay(events), (4, "budget"))

    def test_first_screen_rate_limit(self):
        self.assertEqual(replay(["route", "429"]), (2, "rate limit"))

    def test_one_more_local_continuation_makes_room_for_verification(self):
        events = ["route", "sheet", "scroll", "continue", "continue", "answer"]
        self.assertEqual(replay(events), (4, "unfinished"))
        self.assertEqual(replay(events + ["verify"]), (5, "verified"))
        self.assertEqual(replay(events + ["429"]), (5, "rate limit"))
        self.assertEqual(replay(["verify"]), (0, "unfinished"))
        self.assertEqual(replay(events + ["scroll"]), (4, "budget"))
