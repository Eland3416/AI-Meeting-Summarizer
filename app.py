
"""
AI Meeting Summarizer
Main Streamlit graphical user interface.
"""

from pathlib import Path
from datetime import datetime

import streamlit as st

from summarizer import summarize_meeting
from task_extractor import (
    extract_action_items,
    extract_follow_up_tasks
)


# Application configuration
st.set_page_config(
    page_title="AI Meeting Summarizer",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
SAMPLE_PATH = BASE_DIR / "samples" / "sample_meeting.txt"

MAX_FILE_SIZE = 100 * 1024


# Initialize application state
if "transcript" not in st.session_state:
    st.session_state.transcript = ""

if "results" not in st.session_state:
    st.session_state.results = None

if "upload_key" not in st.session_state:
    st.session_state.upload_key = 0

if "notice" not in st.session_state:
    st.session_state.notice = None


def invalidate_results():
    """Remove outdated results when input changes."""
    st.session_state.results = None


def load_sample():
    """Load the included sample meeting transcript."""

    try:
        st.session_state.transcript = SAMPLE_PATH.read_text(
            encoding="utf-8"
        )

        invalidate_results()
        st.session_state.upload_key += 1
        st.session_state.notice = (
            "success",
            "Sample meeting loaded successfully."
        )

    except OSError:
        st.session_state.notice = (
            "error",
            "The sample meeting file could not be loaded."
        )


def clear_application():
    """Reset the application input and results."""

    st.session_state.transcript = ""
    st.session_state.results = None
    st.session_state.notice = None
    st.session_state.upload_key += 1


def import_transcript():
    """Read an uploaded text file into the application."""

    key = f"upload_{st.session_state.upload_key}"
    uploaded_file = st.session_state.get(key)

    if uploaded_file is None:
        return

    if uploaded_file.size > MAX_FILE_SIZE:
        st.session_state.notice = (
            "error",
            "Please upload a text file smaller than 100 KB."
        )
        return

    try:
        content = uploaded_file.getvalue().decode("utf-8-sig")

        if not content.strip():
            st.session_state.notice = (
                "error",
                "The uploaded file is empty."
            )
            return

        st.session_state.transcript = content
        invalidate_results()

        st.session_state.notice = (
            "success",
            "Meeting transcript uploaded successfully."
        )

    except UnicodeDecodeError:
        st.session_state.notice = (
            "error",
            "Please upload a valid UTF-8 text file."
        )


def create_report(results):
    """Format meeting results as a downloadable report."""

    lines = [
        "AI MEETING SUMMARIZER",
        "=" * 50,
        f"Generated: {results['timestamp']}",
        "",
        "MEETING SUMMARY",
        "-" * 50,
        results["summary"],
        "",
        "ACTION ITEMS",
        "-" * 50
    ]

    if results["action_items"]:
        for number, item in enumerate(
            results["action_items"], start=1
        ):
            lines.append(f"{number}. {item}")
    else:
        lines.append("No action items identified.")

    lines.extend([
        "",
        "FOLLOW-UP TASKS",
        "-" * 50
    ])

    if results["follow_up_tasks"]:
        for number, task in enumerate(
            results["follow_up_tasks"], start=1
        ):
            lines.append(f"{number}. {task}")
    else:
        lines.append("No follow-up tasks identified.")

    lines.extend([
        "",
        "=" * 50,
        "AI-generated content should be reviewed for accuracy."
    ])

    return "\n".join(lines)


# Sidebar
with st.sidebar:
    st.title("📋 Meeting Assistant")

    st.markdown(
        "A local AI-powered application for transforming "
        "meeting transcripts into actionable information."
    )

    st.divider()

    st.subheader("How to Use")

    st.markdown(
        "1. Enter or upload meeting notes.\n"
        "2. Generate a meeting report.\n"
        "3. Review the generated results.\n"
        "4. Download the report."
    )

    st.divider()

    st.subheader("System Information")

    st.write("**AI Model:** FLAN-T5-Small")
    st.write("**Processing:** Local CPU")
    st.write("**Version:** 1.0")

    st.success("No paid API required")

    st.caption(
        "Meeting transcripts are processed locally "
        "on your computer."
    )

    st.divider()

    st.caption(
        "AI-Assisted Software Development Project"
    )


# Main application header
st.title("AI Meeting Summarizer")

st.markdown(
    "Transform meeting transcripts into concise summaries, "
    "action items, and follow-up tasks."
)

st.divider()


# Transcript input section
st.subheader("Meeting Transcript")

st.file_uploader(
    "Upload a meeting transcript",
    type=["txt"],
    key=f"upload_{st.session_state.upload_key}",
    on_change=import_transcript,
    help="Upload a UTF-8 text file smaller than 100 KB."
)

sample_column, clear_column = st.columns(2)

with sample_column:
    st.button(
        "Load Sample Meeting",
        on_click=load_sample,
        use_container_width=True
    )

with clear_column:
    st.button(
        "Clear All",
        on_click=clear_application,
        use_container_width=True
    )


# Display upload and sample notifications
if st.session_state.notice:
    notice_type, message = st.session_state.notice

    if notice_type == "success":
        st.success(message)
    else:
        st.error(message)

    st.session_state.notice = None


st.text_area(
    "Enter or paste meeting notes below",
    key="transcript",
    height=260,
    placeholder="Paste your meeting transcript here...",
    on_change=invalidate_results
)

transcript = st.session_state.transcript.strip()

word_count = len(transcript.split())

st.caption(
    f"Words: {word_count} | Characters: {len(transcript)}"
)

st.caption(
    "Short meeting transcripts are recommended. "
    "The AI model supports up to 512 input tokens, "
    "including its instructions."
)


# Generate meeting report
if st.button(
    "Generate Meeting Report",
    type="primary",
    use_container_width=True
):

    st.session_state.results = None

    if not transcript:
        st.warning(
            "Please enter or upload a meeting transcript."
        )

    else:
        try:
            with st.spinner(
                "Analyzing meeting transcript..."
            ):
                summary = summarize_meeting(transcript)

                action_items = extract_action_items(
                    transcript
                )

                follow_up_tasks = extract_follow_up_tasks(
                    transcript
                )

                st.session_state.results = {
                    "summary": summary,
                    "action_items": action_items,
                    "follow_up_tasks": follow_up_tasks,
                    "word_count": word_count,
                    "timestamp": datetime.now().strftime(
                        "%Y-%m-%d %H:%M"
                    )
                }

            st.success(
                "Meeting report generated successfully!"
            )

        except ValueError as error:
            st.error(f"Input error: {error}")

        except Exception as error:
            st.error(
                "The meeting could not be processed. "
                "Please try again."
            )

            with st.expander("Technical error details"):
                st.code(str(error))


# Display generated results
if st.session_state.results is not None:

    results = st.session_state.results

    st.divider()
    st.header("Meeting Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Action Items",
        len(results["action_items"])
    )

    col2.metric(
        "Follow-up Tasks",
        len(results["follow_up_tasks"])
    )

    col3.metric(
        "Transcript Words",
        results["word_count"]
    )

    summary_tab, actions_tab, followup_tab = st.tabs([
        "Meeting Summary",
        "Action Items",
        "Follow-up Tasks"
    ])

    with summary_tab:
        st.subheader("AI-Generated Summary")
        st.write(results["summary"])

    with actions_tab:
        st.subheader("Identified Action Items")

        if results["action_items"]:
            for number, item in enumerate(
                results["action_items"], start=1
            ):
                st.write(f"{number}. {item}")
        else:
            st.info("No action items were identified.")

    with followup_tab:
        st.subheader("Identified Follow-up Tasks")

        if results["follow_up_tasks"]:
            for number, task in enumerate(
                results["follow_up_tasks"], start=1
            ):
                st.write(f"{number}. {task}")
        else:
            st.info("No follow-up tasks were identified.")

    st.divider()

    report = create_report(results)

    st.download_button(
        label="Download Meeting Report",
        data=report,
        file_name="meeting_report.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.caption(
        "AI-generated summaries and automatically "
        "identified tasks should be reviewed for accuracy."
    )


# Application footer
st.divider()

st.caption(
    "AI Meeting Summarizer | Version 1.0 | "
    "Powered by Python, Streamlit, and FLAN-T5"
)
