from rag.pipeline import ingest_pdf


def process_document(file_path: str, user_id: str):
    ingest_pdf(file_path, user_id)
