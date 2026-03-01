from llama_index.core import VectorStoreIndex
from rag.loaders.pdf_loader import load_pdf
from rag.vectorstore.chroma import get_chroma_store
from rag.index.index_builder import build_index
from rag.query.query_engine import query_index
from rag.embeddings.embedding import get_embedding_model
from rag.llm.llm import get_llm


def ingest_pdf(file_path: str, user_id: str):
    documents = load_pdf(file_path)
    vector_store = get_chroma_store(user_id)

    # Explicitly pass embedding + llm
    build_index(
        documents,
        vector_store,
        embed_model=get_embedding_model(),
        llm=get_llm(),
    )


def ask_question(question: str, user_id: str) -> str:
    vector_store = get_chroma_store(user_id)

    # IMPORTANT: Explicit embed_model
    index = VectorStoreIndex.from_vector_store(
        vector_store,
        embed_model=get_embedding_model(),
    )

    response = query_index(index, question)

    if response is None or str(response).strip() == "":
        return "I could not find this information in the document."

    return str(response)