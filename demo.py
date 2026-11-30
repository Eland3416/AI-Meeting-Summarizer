
"""
Command-line demonstration of the AI Meeting Summarizer.
"""

from pathlib import Path

from summarizer import summarize_meeting
from task_extractor import (
    extract_action_items,
    extract_follow_up_tasks
)


def main():
    """Read a sample meeting and display the generated results."""

    sample_path = (
        Path(__file__).resolve().parent
        / "samples"
        / "sample_meeting.txt"
    )

    try:
        transcript = sample_path.read_text(encoding="utf-8")

        print("\n=== AI MEETING SUMMARIZER ===\n")

        print("Processing meeting transcript...\n")

        summary = summarize_meeting(transcript)
        action_items = extract_action_items(transcript)
        follow_up_tasks = extract_follow_up_tasks(transcript)

        print("MEETING SUMMARY")
        print("-" * 40)
        print(summary)

        print("\nACTION ITEMS")
        print("-" * 40)

        if action_items:
            for number, item in enumerate(action_items, start=1):
                print(f"{number}. {item}")
        else:
            print("No action items identified.")

        print("\nFOLLOW-UP TASKS")
        print("-" * 40)

        if follow_up_tasks:
            for number, task in enumerate(follow_up_tasks, start=1):
                print(f"{number}. {task}")
        else:
            print("No follow-up tasks identified.")

        print("\nProcessing complete.")

    except FileNotFoundError:
        print("Error: Sample meeting file could not be found.")

    except ValueError as error:
        print(f"Input error: {error}")

    except Exception as error:
        print(f"Processing error: {error}")


if __name__ == "__main__":
    main()
