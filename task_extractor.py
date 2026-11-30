
"""
AI Meeting Summarizer
Extracts potential action items and follow-up tasks.
"""

import re


ACTION_PATTERNS = [
    r"\bwill\b",
    r"\bmust\b",
    r"\bshould\b",
    r"\bneeds? to\b",
    r"\bassigned to\b",
    r"\bresponsible for\b",
    r"\bagreed to\b",
    r"\baction item\b"
]

FOLLOW_UP_PATTERNS = [
    r"\bfollow[- ]?up\b",
    r"\bnext meeting\b",
    r"\bmeet again\b",
    r"\bcheck in\b",
    r"\breview progress\b",
    r"\bdeadline\b",
    r"\bdue\b",
    r"\bby (monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
    r"\bnext (week|month)\b",
    r"\btomorrow\b"
]


def split_sentences(transcript):
    """Separate meeting notes into individual sentences."""

    if not isinstance(transcript, str) or not transcript.strip():
        raise ValueError("Meeting transcript cannot be empty.")

    sentences = re.split(r"(?<=[.!?])\s+|\n+", transcript)

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


def extract_action_items(transcript):
    """Identify sentences containing potential action items."""

    sentences = split_sentences(transcript)
    action_items = []

    for sentence in sentences:
        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in ACTION_PATTERNS
        ):
            if sentence not in action_items:
                action_items.append(sentence)

    return action_items


def extract_follow_up_tasks(transcript):
    """Identify potential follow-up tasks and deadlines."""

    sentences = split_sentences(transcript)
    follow_up_tasks = []

    for sentence in sentences:
        if any(
            re.search(pattern, sentence, re.IGNORECASE)
            for pattern in FOLLOW_UP_PATTERNS
        ):
            if sentence not in follow_up_tasks:
                follow_up_tasks.append(sentence)

    return follow_up_tasks
