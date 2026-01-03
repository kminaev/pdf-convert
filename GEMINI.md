# Gemini Code Assistant Context

## Project Overview

This project is a Python script designed to convert PDF documents into Markdown format. It utilizes the `docling` library for the core conversion logic. The main script, `main.py`, takes a source PDF (either a local file path or a URL) and generates a corresponding Markdown file.

### Key Technologies

*   **Language:** Python 3.12
*   **Core Library:** `docling` for document conversion.
*   **Dependency Management:** `pyproject.toml` is present, suggesting usage of modern Python packaging tools like pip, uv, or Poetry.

## Building and Running

### 1. Setup Environment

It is recommended to use `uv` for managing the virtual environment and dependencies, as `uv.lock` is present.

```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt 
# or if using uv
uv pip install -r requirements.txt
```
*TODO: A `requirements.txt` file is not present. The dependencies are listed in `pyproject.toml`*. You can install them using:
```bash
pip install "docling[easyocr]>=2.66.0" "huggingface-hub[hf-xet]>=0.36.0"
```

### 2. Running the Script

The main script can be executed directly. It will convert the PDF specified in the `source` variable in `main.py`.

```bash
python main.py
```

The output will be a Markdown file in the root directory with the same name as the source PDF.

## Development Conventions

*   The project uses a standard Python project structure.
*   The `main` function in `main.py` encapsulates the primary logic.
*   The script is intended to be run from the command line.
