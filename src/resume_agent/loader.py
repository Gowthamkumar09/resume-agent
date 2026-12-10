import fitz  # PyMuPDF
import docx  # python-docx


def extract_text_from_pdf(path: str) -> str:
    with fitz.open(path) as doc:
        return "\n".join(page.get_text() for page in doc)


def extract_text_from_docx(path: str) -> str:
    d = docx.Document(path)
    lines = [p.text for p in d.paragraphs]
    for table in d.tables:  # many resume templates keep content in tables
        for row in table.rows:
            lines.append(" | ".join(c.text for c in row.cells))
    return "\n".join(lines)


def extract_text_from_resume(path: str) -> str:
    p = str(path).lower()
    if p.endswith(".pdf"):
        return extract_text_from_pdf(path)
    if p.endswith(".docx"):
        return extract_text_from_docx(path)
    raise ValueError("Unsupported file format. Use .pdf or .docx")
