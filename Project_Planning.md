# AI Meeting Summarizer — Project Planning Document

## 1. Problem Statement
Reviewing lengthy meeting transcripts manually can be time-consuming. Participants may overlook important decisions, responsibilities, and deadlines. The AI Meeting Summarizer will generate concise summaries and identify potential action items and follow-up tasks to help users remain organized.

## 2. Project Objectives
- Develop a functional local AI-powered meeting summarizer.
- Generate concise summaries and identify potential responsibilities and follow-up tasks.
- Provide a simple browser-based interface and text report export.
- Avoid paid APIs and demonstrate AI-assisted software engineering, testing, documentation, and version control.

## 3. Functional Requirements
| ID | Requirement |
|---|---|
| FR-01 | Accept manually entered meeting transcripts. |
| FR-02 | Support UTF-8 .txt file uploads. |
| FR-03 | Generate summaries using a pretrained AI model. |
| FR-04 | Identify potential action items. |
| FR-05 | Identify potential follow-up tasks and deadlines. |
| FR-06 | Display results in separate sections. |
| FR-07 | Download results as a text file. |
| FR-08 | Validate input before processing. |
| FR-09 | Display understandable error messages. |
| FR-10 | Clear input and process another meeting. |

## 4. System Features
Text entry, transcript upload, local AI summarization, task extraction, organized results, text export, and input validation. Users review generated results before relying on them.

## 5. Software Design
The modular application separates the Streamlit interface (`app.py`), AI summarization (`summarizer.py`), and task extraction (`task_extractor.py`). The original validated transcript is passed to both processing modules; results are combined for display and export. Task extraction uses rule-based patterns to keep implementation simple. Unknown owners and deadlines must not be invented.

Workflow: User → Streamlit interface → Input validation → Summary generation and task extraction → Results display → Optional text export.

## 6. Technology Stack
Python, Streamlit, Hugging Face Transformers, PyTorch, Windows PowerShell, Notepad or IDLE, Git, GitHub, unittest, and Markdown. The initial FLAN-T5-Small model was replaced with DistilBART-CNN (sshleifer/distilbart-cnn-12-6) after summary quality issues. The final design uses CPU inference and rule-based task extraction. No OpenAI API or Visual Studio is required.

## 7. Development Timeline
| Phase | Activity | Estimated duration |
|---|---|---|
| 1 | Planning and requirements | 1 hour |
| 2 | Environment and repository setup | 30–60 minutes |
| 3 | Core AI summarization | 2–3 hours |
| 4 | Interface and task extraction | 2–3 hours |
| 5 | Testing and debugging | 1–2 hours |
| 6 | Documentation and screenshots | 1–2 hours |
| 7 | Final review and submission | 30 minutes |

Estimates depend on model download and hardware compatibility. Target 20 meaningful Git commits and 15 genuine AI interactions, exceeding the assignment minimum of 10 each.
