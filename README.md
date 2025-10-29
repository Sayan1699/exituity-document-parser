
# Exituity Document Parsing Module

A modular service that converts uploaded documents (PDFs, images, spreadsheets, DOCX, and text) into standardized JSON with text, detected tables, and useful metadata (page, file type, extraction confidence).

## Why this design
- **Modular Parsers**: One parser per type keeps the code clean and easy to extend.
- **Consistent JSON**: All outputs share a single schema for downstream pipelines.
- **Graceful OCR**: Image OCR via Tesseract *if available*; otherwise continues without hard failure.
- **Tables Preserved**: Uses source-appropriate methods (pdfplumber/docx/pandas) to keep row/column structure.

## Features
- Text extraction (with OCR for images when possible)
- Table detection + cell-level preservation
- Metadata: file_name, file_type, size, page count, extraction confidence + extras
- CLI supports single file or bulk directory mode

## Install
```bash
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
# For OCR: install Tesseract binary (e.g., `brew install tesseract` or OS packages)
```

## Usage
Single file to stdout:
```bash
python main.py /path/to/file.pdf
```

Single file to JSON:
```bash
python main.py /path/to/file.pdf -o output.json
```

Directory (writes one JSON per input into `parsed_outputs/` unless `-o` provided):
```bash
python main.py /path/to/folder
```

## JSON schema (high level)
```json
{
  "metadata": {
    "file_name": "sample.pdf",
    "file_type": "pdf",
    "size_bytes": 1234,
    "pages": 2,
    "extraction_confidence": 0.8,
    "extra": {}
  },
  "pages": [{"number":1,"text":"..."}, ...],
  "tables": [{
    "page": 1,
    "n_rows": 3,
    "n_cols": 2,
    "cells": [{"row":0,"col":0,"text":"A1"}],
    "source": "pdfplumber | docx | pandas",
    "confidence": 0.75
  }]
}
```

## Assumptions
- DOCX has no real "pages": treated logically as a single page.
- Table confidence is heuristic (source-dependent). OCR confidence is averaged from Tesseract when available.
- Spreadsheets are treated as tables per sheet (entire sheet).

## Extending
Create a new parser in `exituity_parser/parsers/your_parser.py` implementing:
```python
class YourParser(BaseParser):
    def can_handle(self, path: str) -> bool: ...
    def parse(self, path: str) -> Optional[ParsedDocument]: ...
```
Add it to `PARSERS` in `orchestrator.py`.

## Example
Quick sanity check using the included samples:
```bash
python main.py sample_inputs -o sample_outputs
```
