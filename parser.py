from PyPDF2 import PdfReader
from docx import Document

def extract_pdf(pdf):

    pdf.seek(0)

    reader = PdfReader(pdf)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


def extract_docx(file):

    document = Document(file)

    text = ""

    for para in document.paragraphs:

        text += para.text + "\n"

    return text


def extract_text(file):

    filename = file.name.lower()

    if filename.endswith(".pdf"):
        return extract_pdf(file)

    elif filename.endswith(".docx"):
        return extract_docx(file)

    else:
        return ""

