from llama_index.core import VectorStoreIndex
from core.config import TOP_K, SIMILARITY_THRESHOLD
from rag.llm.llm import get_llm


def query_index(index: VectorStoreIndex, question: str):
    retriever = index.as_retriever(
        similarity_top_k=TOP_K
    )

    nodes = retriever.retrieve(question)

    print("\n===== RETRIEVAL DEBUG =====")
    print("Question:", question)
    print("Retrieved Nodes:", len(nodes))

    for i, node in enumerate(nodes):
        print(f"\nNode {i+1}")
        print("Score:", node.score)
        print("Text Preview:", node.node.text[:300])
        print("-" * 50)

    if not nodes:
        return None

    best_score = nodes[0].score or 0.0

    print("Best Score:", best_score)
    print("===========================\n")

    if best_score < SIMILARITY_THRESHOLD:
        return None

    query_engine = index.as_query_engine(
        similarity_top_k=TOP_K,
        response_mode="compact"
    )

    return query_engine.query(question)