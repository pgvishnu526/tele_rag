from llama_index.core.node_parser import SentenceSplitter
from core.config import CHUNK_SIZE, CHUNK_OVERLAP


def get_node_parser():
    return SentenceSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        include_metadata=True
    )
