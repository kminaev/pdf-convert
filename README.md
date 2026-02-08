
# PDF Convert

A tool to convert PDF files to Markdown or extract images from them.

## Installation

1. Delete venv
2. uv venv
3. uv add git+https://github.com/pallets/markupsafe@3.0.2
4. uv add torch==2.4.1+cu118  torchvision==0.19.1+cu118 --index-url https://download.pytorch.org/whl/cu118
5. add 
```toml
dependencies = [
    "markupsafe",
    "torch==2.4.1+cu118",
    "torchvision==0.19.1+cu118",
    "docling[easyocr]>=2.66.0",
    "huggingface-hub[hf-xet]>=0.36.0"
]

[tool.uv]
# Limit resolution to specific platforms
environments = ["sys_platform == 'linux'", "sys_platform == 'win32'"]


```
6. uv sync
7. python -c "import torch; print(torch.cuda.is_available())"
True

8. The flash attention feature provides performance benefits for transformer models, but for OCR tasks like EasyOCR, the performance difference is typically minimal. The warning can safely be ignored for your use case.

run as administrator

## Usage

```bash
# Run with uv
uv run python main.py [OPTIONS]
```

### Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--action` | `-a` | Action to perform: `convert` (PDF to Markdown) or `extract-images` (extract images from PDFs) | `convert` |
| `--dir` | `-d` | Directory containing PDF files | `./files` |
| `--help` | `-h` | Show help message | - |

### Examples

```bash
# Convert all PDFs in the default ./files directory to Markdown
uv run python main.py

# Convert PDFs in a custom directory
uv run python main.py --dir ./my-pdfs
uv run python main.py -d ./my-pdfs

# Extract images from PDFs (placeholder - not yet implemented)
uv run python main.py --action extract-images
uv run python main.py -a extract-images

# Extract images from PDFs in a custom directory
uv run python main.py --action extract-images --dir ./my-pdfs
uv run python main.py -a extract-images -d ./my-pdfs

# Show help
uv run python main.py --help
uv run python main.py -h
```

## Project Structure

```
pdf-convert/
├── main.py          # Main application script
├── pyproject.toml   # Project configuration
├── files/           # Input directory for PDF files
├── results/         # Output directory for converted files
└── README.md        # This file
```
