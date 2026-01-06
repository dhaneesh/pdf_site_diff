import pdfplumber

def load_pdf_clauses(pdf_path: str) -> list[str]:
    clauses = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue
            for line in text.split("\n"):
                line = line.strip()
                if len(line) > 20:
                    clauses.append(line)
    return clauses
