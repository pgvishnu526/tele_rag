from fastapi import FastAPI
from api.rag import router as rag_router

app = FastAPI(title="Telegram RAG Backend")

app.include_router(rag_router)


@app.get("/health")
def health():
    return {"status": "ok"}
