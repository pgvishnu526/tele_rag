from sentence_transformers import SentenceTransformer
from llama_index.core.embeddings import BaseEmbedding
from pydantic import PrivateAttr
from core.config import EMBED_MODEL_NAME


class LocalEmbedding(BaseEmbedding):
    # Declare private attribute
    _model: SentenceTransformer = PrivateAttr()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Use a local cache to avoid system-level cache corruption issues
        self._model = SentenceTransformer(
            EMBED_MODEL_NAME,
            cache_folder="./model_cache"
        )

    # Used during indexing
    def _get_text_embedding(self, text: str):
        return self._model.encode(text).tolist()

    # Used during querying
    def _get_query_embedding(self, query: str):
        return self._model.encode(query).tolist()

    # Async versions (required)
    async def _aget_text_embedding(self, text: str):
        return self._get_text_embedding(text)

    async def _aget_query_embedding(self, query: str):
        return self._get_query_embedding(query)


def get_embedding_model():
    return LocalEmbedding()