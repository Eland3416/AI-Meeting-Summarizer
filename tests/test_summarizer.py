
"""
Tests for the local AI summarization module.
"""

import unittest

from summarizer import (
    load_model,
    summarize_meeting
)


SAMPLE_TRANSCRIPT = (
    "The development team met to discuss the upcoming "
    "website launch. John reported that the homepage "
    "was nearly complete. Sarah identified several "
    "issues with the login system. The team decided "
    "to prioritize resolving existing bugs before "
    "adding new features. Michael will update the "
    "database documentation. Emily will prepare the "
    "project presentation. The team agreed to meet "
    "again on Monday to review progress."
)


class TestSummarizer(unittest.TestCase):

    def test_empty_transcript(self):
        with self.assertRaises(ValueError):
            summarize_meeting("")

    def test_whitespace_transcript(self):
        with self.assertRaises(ValueError):
            summarize_meeting("   ")

    def test_invalid_input_type(self):
        with self.assertRaises(ValueError):
            summarize_meeting(None)

    def test_model_loading(self):
        tokenizer, model = load_model()

        self.assertIsNotNone(tokenizer)
        self.assertIsNotNone(model)

    def test_summary_generation(self):
        summary = summarize_meeting(SAMPLE_TRANSCRIPT)

        self.assertIsInstance(summary, str)
        self.assertTrue(summary.strip())

    def test_summary_compression(self):
        summary = summarize_meeting(SAMPLE_TRANSCRIPT)

        original_words = len(SAMPLE_TRANSCRIPT.split())
        summary_words = len(summary.split())

        self.assertLess(summary_words, original_words)

    def test_short_transcript(self):
        transcript = "The meeting ended successfully."

        result = summarize_meeting(transcript)

        self.assertEqual(result, transcript)

    def test_excessive_input_length(self):
        transcript = "Meeting discussion. " * 2000

        with self.assertRaises(ValueError):
            summarize_meeting(transcript)


if __name__ == "__main__":
    unittest.main()
