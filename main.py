from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions, EasyOcrOptions
from pathlib import Path
from docling.datamodel.base_models import InputFormat

def main():

    #source = "https://arxiv.org/pdf/2408.09869" #"./files/БО 9 мес 2025 + пояснения.pdf"  # file path or URL
    source = "./files/Отчетность+пояснения_9м_2025.pdf"  # file path or URL
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = True
    pipeline_options.ocr_options = EasyOcrOptions(lang=["ru"])
    converter = DocumentConverter(
        format_options={
           InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )
    doc = converter.convert(source).document

    #print(doc.export_to_markdown())  # output: "### Docling Technical Report[...]"
    res = doc.export_to_markdown()  # output: "### Docling Technical Report[...]"

    # Derive output filename from source variable with .md extension
    output_file = Path(source).stem + ".md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(res)

if __name__ == "__main__":
    main()
