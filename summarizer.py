
"""
AI Meeting Summarizer
Handles local AI model loading and meeting summarization.
"""

import torch
from functools import lru_cache
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "sshleifer/distilbart-cnn-12-6"
MAX_INPUT_TOKENS = 1024


@lru_cache(maxsize=1)
def load_model():
    """Load and cache the pretrained summarization model."""

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForSeq2SeqLM.from_pretrained(
        MODEL_NAME
    )

    model.eval()

    return tokenizer, model


def summarize_meeting(transcript):
    """Generate a concise summary of a meeting transcript."""

    if not isinstance(transcript, str) or not transcript.strip():
        raise ValueError("Meeting transcript cannot be empty.")

    transcript = " ".join(transcript.split())

    tokenizer, model = load_model()

    inputs = tokenizer(
        transcript,
        return_tensors="pt"
    )

    input_length = inputs["input_ids"].shape[1]

    if input_length > MAX_INPUT_TOKENS:
        raise ValueError(
            "Meeting transcript is too long. "
            "Please provide a shorter transcript."
        )

    # Very short transcripts do not require compression.
    if input_length <= 25:
        return transcript

    # Adjust summary length according to transcript length.
    max_length = min(120, max(15, input_length // 2))
    min_length = min(30, max_length // 2)

    with torch.inference_mode():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_length,
            min_new_tokens=min_length,
            num_beams=4,
            length_penalty=1.0,
            early_stopping=True,
            no_repeat_ngram_size=3,
            do_sample=False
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
