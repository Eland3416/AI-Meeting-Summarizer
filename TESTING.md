\# AI Meeting Summarizer — Software Testing Report



\## 1. Testing Overview



The AI Meeting Summarizer was tested throughout development to evaluate functionality, reliability, input validation, error handling, and usability. Testing consisted of automated Python tests and manual testing of the Streamlit graphical user interface.



\## 2. Testing Environment



\- Operating System: Windows

\- Programming Language: Python 3.12

\- Testing Framework: Python unittest

\- User Interface: Streamlit

\- AI Model: DistilBART-CNN

\- Processing Environment: Local CPU

\- Version Control: Git and GitHub



\## 3. Automated Testing Results



| Test Module | Total Tests | Passed | Failed |

|---|---:|---:|---:|

| Task Extraction | 11 | 11 | 0 |

| AI Summarization | 8 | 8 | 0 |

| Total | 19 | 19 | 0 |



The automated tests evaluated sentence splitting, multiline transcript processing, action item extraction, follow-up task extraction, duplicate detection, input validation, model loading, summary generation, and summary compression.



The automated test suite was executed using:



`python -m unittest discover -s tests -v`



\## 4. Manual Application Testing



| Test ID | Feature Tested | Result |

|---|---|---|

| TC-01 | Application startup | Pass |

| TC-02 | Sample meeting loading | Pass |

| TC-03 | Manual transcript input | Pass |

| TC-04 | Text file upload | Pass |

| TC-05 | AI summary generation | Pass |

| TC-06 | Action item extraction | Pass |

| TC-07 | Follow-up task extraction | Pass |

| TC-08 | Meeting report download | Pass |

| TC-09 | Empty input validation | Pass |

| TC-10 | Whitespace input validation | Pass |

| TC-11 | Excessive transcript length | Pass |

| TC-12 | Clear All functionality | Pass |

| TC-13 | Repeated report generation | Pass |

| TC-14 | Input modification and result reset | Pass |

| TC-15 | Empty file validation | Pass |



\## 5. Bugs Identified and Resolved



\### Git Environment Configuration



Git was installed but was initially inaccessible through PowerShell. The installation and environment configuration were corrected, allowing Git commands to execute successfully.



\### Incomplete Multiline Sentences



The original sentence extraction function incorrectly separated sentences containing line breaks. Whitespace normalization was introduced to preserve complete sentences.



\### Excessively Long AI Summaries



The original FLAN-T5-Small model generated summaries that repeated much of the original transcript. Generation parameters and instructions were adjusted to encourage shorter summaries.



\### Insufficient Summary Content



After adjusting the generation parameters, FLAN-T5-Small occasionally produced only the meeting title. The model was replaced with DistilBART-CNN, a pretrained model specifically designed for text summarization.



\## 6. Known Limitations



\- Meeting transcripts are limited to 1,024 model input tokens.

\- Uploaded files must use the supported UTF-8 text format.

\- AI-generated summaries may omit or misinterpret information.

\- Rule-based task extraction may not identify every responsibility or deadline.

\- Some tasks may appear in both action item and follow-up categories.

\- Processing speed depends on available computer resources.

\- Audio transcription and live meeting recording are outside the current project scope.



\## 7. Future Testing Improvements



Future development could include larger transcript datasets, quantitative summary accuracy evaluations, performance benchmarking, additional file format testing, and automated graphical interface testing.



\## 8. Conclusion



The testing process demonstrated that the AI Meeting Summarizer can perform its intended core functions. Automated and manual testing helped identify development issues and supported improvements to the application's reliability, usability, and maintainability.



The application successfully integrates local AI summarization, rule-based task extraction, a graphical user interface, and downloadable meeting reports without requiring a paid AI API.



