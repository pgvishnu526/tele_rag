from llama_index.core import VectorStoreIndex, StorageContext
from rag.chunking.node_parser import get_node_parser
from rag.embeddings.embedding import get_embedding_model


def build_index(documents, vector_store, embed_model=None, llm=None):
    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )

    index = VectorStoreIndex.from_documents(
        documents=documents,
        storage_context=storage_context,
        embed_model=embed_model or get_embedding_model(),
        llm=llm,
        node_parser=get_node_parser(),
        show_progress=True
    )

    return index
