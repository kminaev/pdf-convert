from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions, EasyOcrOptions
from pathlib import Path
from docling.datamodel.base_models import InputFormat
from docling.datamodel.accelerator_options import AcceleratorOptions, AcceleratorDevice

def main():
    pdf_dir = Path("./files")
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

if __name__ == "__main__":
    main()
