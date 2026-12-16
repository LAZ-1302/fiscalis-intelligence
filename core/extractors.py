import fitz
from docx import Document
from pptx import Presentation
from openpyxl import load_workbook
from pathlib import Path


def extract_pdf(file_path):
    content = []

    pdf = fitz.open(file_path)

    for page_number, page in enumerate(pdf, start=1):
        text = page.get_text()

        if text.strip():
            content.append({
                "text": text,
                "page": page_number
            })

    pdf.close()
    return content


def extract_docx(file_path):
    document = Document(file_path)
    content = []

    for index, paragraph in enumerate(document.paragraphs):
        if paragraph.text.strip():
            content.append({
                "text": paragraph.text,
                "page": index + 1
            })

    return content


def extract_pptx(file_path):
    presentation = Presentation(file_path)
    content = []

    for slide_number, slide in enumerate(presentation.slides, start=1):
        texts = []

        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                texts.append(shape.text)

        if texts:
            content.append({
                "text": "\n".join(texts),
                "page": slide_number
            })

    return content


def extract_xlsx(file_path):
    workbook = load_workbook(file_path, data_only=True)
    content = []

    for sheet in workbook.worksheets:
        rows = []

        for row in sheet.iter_rows(values_only=True):
            values = [str(value) for value in row if value is not None]

            if values:
                rows.append(" | ".join(values))

        if rows:
            content.append({
                "text": f"Sheet: {sheet.title}\n" + "\n".join(rows),
                "page": 1
            })

    return content


def extract_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return [{"text": text, "page": 1}]


def extract_document(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension == ".docx":
        return extract_docx(file_path)

    elif extension == ".pptx":
        return extract_pptx(file_path)

    elif extension == ".xlsx":
        return extract_xlsx(file_path)

    elif extension == ".txt":
        return extract_txt(file_path)

    else:
        raise ValueError(f"Unsupported file format: {extension}")