# AI Meeting Summarizer

## Project Overview
A local Python application that converts meeting transcripts into concise summaries, potential action items and follow-up tasks. Developed for an AI-Assisted Software Development course, it combines a pretrained summarization model with rule-based extraction. No paid API or Visual Studio is required.

## Features
- Paste meeting notes or upload UTF-8 `.txt` files.
- Load a fictional sample meeting.
- Generate summaries locally using DistilBART-CNN.
- Identify potential responsibilities, deadlines and follow-ups using regular expressions.
- Review results in separate tabs with transcript and task counts.
- Download a plain-text meeting report or clear the application.
- Receive feedback for invalid input and processing errors.

## Installation Instructions
Prerequisites: Windows, Python 3.12, Git, sufficient memory and disk space, and internet access for initial downloads.

In PowerShell:

```powershell
git clone https://github.com/Eland3416/AI-Meeting-Summarizer.git
cd AI-Meeting-Summarizer
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
```

If activation is blocked, use `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and retry. The first model execution downloads approximately 1.2 GB of model weights; subsequent runs can use the cached model.

## Usage Guide

```powershell
python -m streamlit run app.py
```

Open http://localhost:8501 if the browser does not open automatically. Enter notes, upload a text file, or select **Load Sample Meeting**. Select **Generate Meeting Report**, review the three results tabs, and download the report. Use **Clear All** to start another meeting. Stop the server with Ctrl+C.

Uploads are limited to 100 KB; the model accepts at most 1,024 input tokens. Very short transcripts may be returned unchanged. Review generated content for accuracy. Task extraction is heuristic and categories may overlap.

For a console demonstration and automated tests:

```powershell
python demo.py
python -m unittest discover -s tests -v
```

See [TESTING.md](TESTING.md) for testing methodology and results.

## Screenshots
See the [screenshots folder](screenshots/) for application demonstrations and testing evidence.

## Technologies Used
Python 3.12, Streamlit, PyTorch (CPU), Hugging Face Transformers, DistilBART-CNN (`sshleifer/distilbart-cnn-12-6`), regular expressions, unittest, Git and GitHub.

The interface (`app.py`) calls `summarizer.py` and `task_extractor.py` independently, then combines their results for display and export. `demo.py` provides a command-line demonstration.

Additional documentation: [Project planning](Project_Planning.md), [Requirements](requirements.md), [AI Usage Log](AI_Usage_Log.md).

## Future Enhancements
- Chunk long transcripts to support longer meetings.
- Improve semantic task extraction and summary accuracy.
- Support PDF, Word and audio inputs.
- Add performance benchmarks and automated interface tests.

## Author
Evan Landry — Computer Science student, Lamar University.
