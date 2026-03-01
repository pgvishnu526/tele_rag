from fastapi import APIRouter, UploadFile
import shutil
import os
from core.config import TEMP_DIR
from services.document_service import process_document
from services.qa_service import answer_question

router = APIRouter()


@router.post("/upload")
def upload_pdf(user_id: str, file: UploadFile):
    os.makedirs(TEMP_DIR, exist_ok=True)
    file_path = os.path.join(TEMP_DIR, file.filename)

    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    process_document(file_path, user_id)

    return {"status": "PDF processed"}


@router.get("/query")
def query_doc(user_id: str, question: str):
    answer = answer_question(question, user_id)
    return {"answer": answer}
