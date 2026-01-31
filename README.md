
1. Delete venv
2. uv venv
3. uv add git+https://github.com/pallets/markupsafe@3.0.2
4. uv add torch==2.4.1+cu118  torchvision==0.19.1+cu118 --index-url https://download.pytorch.org/whl/cu118
5. add 
'''toml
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


'''
6. uv sync
7. python -c "import torch; print(torch.cuda.is_available())"
True

8. The flash attention feature provides performance benefits for transformer models, but for OCR tasks like EasyOCR, the performance difference is typically minimal. The warning can safely be ignored for your use case.