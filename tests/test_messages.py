import unittest

from messages import Row, receive, unread_conversations


class MessagesTest(unittest.TestCase):
    def test_empty_inbox(self):
        self.assertEqual(unread_conversations([]), 0)

    def test_unread_divider_and_read_message(self):
        rows = [Row("divider", "coffee", True), Row("message", "coffee", False)]
        self.assertEqual(unread_conversations(rows), 0)

    def test_count_each_conversation_once(self):
        rows = [Row("message", thread, True) for thread in ("coffee", "tea", "coffee")]
        self.assertEqual(unread_conversations(rows), 2)

    def test_lost_ack_and_retry(self):
        chat = {}
        self.assertTrue(receive(chat, "A", "On my way."))
        self.assertFalse(receive(chat, "A", "On my way."))
        self.assertEqual(chat, {"A": "On my way."})

    def test_identical_words_and_late_retry(self):
        chat = {}
        for message_id in ("A", "B", "A"):
            receive(chat, message_id, "On my way.")
        self.assertEqual(list(chat.items()), [("A", "On my way."), ("B", "On my way.")])
