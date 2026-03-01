import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore
from core.config import CHROMA_DIR


def get_chroma_store(user_id: str):
    # Use PersistentClient for multi-user data storage
    client = chromadb.PersistentClient(path=CHROMA_DIR)

    collection = client.get_or_create_collection(
        name=f"user_{user_id}"
    )

    return ChromaVectorStore(chroma_collection=collection)
