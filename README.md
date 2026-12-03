# dec3rdgenai

GenAI lecture work from 3 December 2026: loading a PDF, reading Excel sheets, and splitting text into chunks for embeddings.

## Files

- `load.py` — extracts text from a PDF with pypdf
- `excel_ext.py` — reads an Excel sheet and lists all sheet names with pandas
- `split.py` — splits text into chunks with LangChain's `RecursiveCharacterTextSplitter`
- `requirement.txt` — dependencies
- `sample pdf/` — sample PDF and Excel sheet used for testing

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirement.txt
```
