# Assignment 2 – Text Document Analyzer

This program analyzes a plain text document and generates word frequency
statistics. It normalizes text, removes stop words, ignores short words,
and computes summary statistics such as total words, unique words,
average word length, longest word, and most frequent word.

---

## How to Run

### 1. Setup
From the `text_document_analyzer` directory:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install pytest
```
### 2. Run Tests
Run unit tests to verify text processing, counting, and statistics logic:

```powershell
$env:PYTHONPATH = "src"
pytest
```
### 3. (Optional) Run Demo
Run the demo to analyze the sample text file and generate a report:

```powershell
$env:PYTHONPATH = "src"
python -m text_analyzer.demo
```