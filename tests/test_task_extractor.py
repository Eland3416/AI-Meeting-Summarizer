
"""
Unit tests for action item and follow-up task extraction.
"""

import unittest

from task_extractor import (
    split_sentences,
    extract_action_items,
    extract_follow_up_tasks
)


class TestTaskExtractor(unittest.TestCase):

    def test_sentence_splitting(self):
        transcript = "The meeting started. John will finish the report."

        expected = [
            "The meeting started.",
            "John will finish the report."
        ]

        self.assertEqual(
            split_sentences(transcript),
            expected
        )

    def test_multiline_sentence(self):
        transcript = (
            "John will complete the homepage\n"
            "and submit it by Friday."
        )

        expected = [
            "John will complete the homepage "
            "and submit it by Friday."
        ]

        self.assertEqual(
            split_sentences(transcript),
            expected
        )

    def test_action_item_extraction(self):
        transcript = (
            "The team discussed the project. "
            "John will complete the homepage. "
            "Sarah needs to test the login system."
        )

        expected = [
            "John will complete the homepage.",
            "Sarah needs to test the login system."
        ]

        self.assertEqual(
            extract_action_items(transcript),
            expected
        )

    def test_follow_up_extraction(self):
        transcript = (
            "The team discussed the project. "
            "John will finish the report by Friday. "
            "The team agreed to meet again on Monday."
        )

        expected = [
            "John will finish the report by Friday.",
            "The team agreed to meet again on Monday."
        ]

        self.assertEqual(
            extract_follow_up_tasks(transcript),
            expected
        )

    def test_no_action_items(self):
        transcript = "The meeting discussed last year's results."

        self.assertEqual(
            extract_action_items(transcript),
            []
        )

    def test_no_follow_up_tasks(self):
        transcript = "The meeting ended successfully."

        self.assertEqual(
            extract_follow_up_tasks(transcript),
            []
        )

    def test_duplicate_action_items(self):
        transcript = (
            "John will complete the report. "
            "John will complete the report."
        )

        self.assertEqual(
            extract_action_items(transcript),
            ["John will complete the report."]
        )

    def test_case_insensitive_extraction(self):
        transcript = "John WILL complete the report."

        self.assertEqual(
            extract_action_items(transcript),
            ["John WILL complete the report."]
        )

    def test_empty_transcript(self):
        with self.assertRaises(ValueError):
            extract_action_items("")

    def test_whitespace_transcript(self):
        with self.assertRaises(ValueError):
            extract_follow_up_tasks("   ")

    def test_invalid_input_type(self):
        with self.assertRaises(ValueError):
            split_sentences(None)


if __name__ == "__main__":
    unittest.main()
