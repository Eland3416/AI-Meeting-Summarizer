# AI Meeting Summarizer — Requirements Specification

## Functional Requirements
| ID | Requirement | Acceptance criterion |
|---|---|---|
| FR-01 | Manual transcript entry | User can paste meeting text. |
| FR-02 | Text file upload | Valid UTF-8 .txt file can be read; invalid files are rejected. |
| FR-03 | AI summarization | Valid sample transcript produces a nonempty model-generated summary. |
| FR-04 | Action items | Explicit tasks in a sample transcript are identified for review. |
| FR-05 | Follow-ups | Explicit follow-up activities and deadlines are identified where possible; missing information is not invented. |
| FR-06 | Results display | Summary, actions, and follow-ups appear in distinct sections. |
| FR-07 | Export | Downloaded text report contains displayed results. |
| FR-08 | Validation | Empty, whitespace-only, and unsupported or oversized input is rejected with feedback. |
| FR-09 | Error handling | Model loading and processing failures produce readable messages. |
| FR-10 | Reset | User can clear input and results and start a new meeting. |

## Non-functional Requirements
- Usability: clear labels and straightforward browser interface.
- Maintainability: modular Python files, meaningful names, consistent style, and useful comments.
- Reliability: automated unit tests for validation, extraction, and report formatting; manual end-to-end AI tests.
- Privacy: process transcripts locally; do not intentionally send transcripts to external services or persist them automatically. Disable optional usage telemetry where supported.
- Performance: select a CPU-compatible model and establish a practical input limit after hardware testing. Display progress during processing.
- Portability: support the selected Windows Python environment and document installation and dependencies.
- Accuracy: generated content is advisory and requires human review; avoid inventing task owners or deadlines.

## Assumptions
- User has a Windows computer with sufficient storage and memory for the selected model.
- Internet access is available for initial package and model downloads.
- Transcripts are primarily English, plain text, and supplied by the user.
- Model selection, supported Python version, and input size limits will be confirmed during development.

## Project Scope
### In scope
Local single-user web application, text entry and upload, pretrained AI summarization, task and follow-up extraction, results display, text export, validation, testing, and documentation.

### Out of scope
Live meeting recording, audio transcription, video conferencing integration, accounts, databases, cloud hosting, paid APIs, and model training from scratch.

## Verification and Deliverables
Maintain at least 10 genuine AI usage entries and 10 meaningful Git commits (targets: 15 and 20 respectively). Deliver complete source code, GitHub link, requirements.md, README.md, AI usage log, screenshots or demonstration materials, and a working application. Retain the project planning document as required by the assignment.
