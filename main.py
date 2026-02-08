import argparse
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions, EasyOcrOptions
from pathlib import Path
from docling.datamodel.base_models import InputFormat
from docling.datamodel.accelerator_options import AcceleratorOptions, AcceleratorDevice


def convert_pdfs(pdf_dir: Path):
    """Convert all PDF files in the specified directory to Markdown."""
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = True
    pipeline_options.ocr_options = EasyOcrOptions(lang=["ru"])
    pipeline_options.accelerator_options = AcceleratorOptions(
        device=AcceleratorDevice.CUDA if True else AcceleratorDevice.CPU
    )
    converter = DocumentConverter(
        format_options={
           InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )

    for pdf_path in pdf_dir.glob("*.pdf"):
        doc = converter.convert(str(pdf_path)).document
        
        res = doc.export_to_markdown()
        output_file = pdf_path.stem + ".md"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(res)


def extract_images(pdf_dir: Path):
    """Extract images from all PDF files in the specified directory."""
    # TODO: Implement image extraction functionality
    print(f"Extracting images from PDFs in {pdf_dir}")
    for pdf_path in pdf_dir.glob("*.pdf"):
        print(f"  Processing: {pdf_path.name}")
    print("Image extraction not yet implemented.")


def main():
    parser = argparse.ArgumentParser(
        description="Convert PDF files to Markdown or extract images from them."
    )
    parser.add_argument(
        "--action", "-a",
        choices=["convert", "extract-images"],
        default="convert",
        help="Action to perform: 'convert' (PDF to Markdown) or 'extract-images' (extract images from PDFs). Default: convert"
    )
    parser.add_argument(
        "--dir", "-d",
        type=Path,
        default=Path("./files"),
        help="Directory containing PDF files. Default: ./files"
    )
    
    args = parser.parse_args()
    
    pdf_dir = args.dir
    
    if not pdf_dir.exists():
        print(f"Error: Directory '{pdf_dir}' does not exist.")
        return
    
    if args.action == "convert":
        convert_pdfs(pdf_dir)
    elif args.action == "extract-images":
        extract_images(pdf_dir)


if __name__ == "__main__":
    main()
