
"""
AI Meeting Summarizer
Handles local AI model loading and meeting summarization.
"""

import torch
from functools import lru_cache
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "google/flan-t5-small"
MAX_INPUT_TOKENS = 512


@lru_cache(maxsize=1)
def load_model():
    """Load and cache the pretrained AI model."""

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

    model.eval()

    return tokenizer, model


def summarize_meeting(transcript):
    """Generate a concise summary of a meeting transcript."""

    if not isinstance(transcript, str) or not transcript.strip():
        raise ValueError("Meeting transcript cannot be empty.")

    transcript = " ".join(transcript.split())

    tokenizer, model = load_model()

    prompt = (
        "Summarize the following meeting in two or three "
        "short sentences. Focus on the main topic, "
        "important decisions, and assigned tasks. "
        "Use only information from the meeting.\n\n"
        f"Meeting: {transcript}\n\nSummary:"
    )

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    input_length = inputs["input_ids"].shape[1]

    if input_length > MAX_INPUT_TOKENS:
        raise ValueError(
            "Meeting transcript is too long. "
            "Please provide a shorter transcript."
        )

    # Limit output length relative to transcript length.
    transcript_length = len(
        tokenizer.encode(
            transcript,
            add_special_tokens=False
        )
    )

    summary_length = min(
        80,
        max(10, transcript_length // 2)
    )

    with torch.inference_mode():
        outputs = model.generate(
            **inputs,
            max_new_tokens=summary_length,
            num_beams=4,
            do_sample=False,
            length_penalty=0.8,
            no_repeat_ngram_size=3
        )

    summary = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    ).strip()

    if not summary:
        raise RuntimeError(
            "The AI model could not generate a summary."
        )

    return summary
