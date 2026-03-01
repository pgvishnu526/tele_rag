import fitz
from llama_index.core import Document


def load_pdf(file_path: str) -> list[Document]:
    doc = fitz.open(file_path)
    pages = []

    for page in doc:
        text = page.get_text().strip()
        if text:
            pages.append(text)

    full_text = "\n".join(pages)

    return [
        Document(
            text=full_text,
            metadata={"source": file_path}
        )
    ]
