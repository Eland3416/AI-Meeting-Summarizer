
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

    transcript = transcript.strip()

    tokenizer, model = load_model()

    prompt = (
        "Summarize the following meeting notes. "
        "Include the main discussion points and decisions. "
        "Do not add information that is not in the notes.\n\n"
        f"{transcript}"
    )

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    if inputs["input_ids"].shape[1] > MAX_INPUT_TOKENS:
        raise ValueError(
            "Meeting transcript is too long. "
            "Please provide a shorter transcript."
        )

    with torch.inference_mode():
        outputs = model.generate(
            **inputs,
            max_new_tokens=150,
            num_beams=4,
            do_sample=False,
            no_repeat_ngram_size=3
        )

    summary = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return summary.strip()
