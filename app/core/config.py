import os
from dotenv import load_dotenv

load_dotenv()

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
CHROMA_DIR = os.path.join(DATA_DIR, "chroma")
TEMP_DIR = os.path.join(DATA_DIR, "temp")

# RAG tuning
CHUNK_SIZE = 512
CHUNK_OVERLAP = 64
TOP_K = 5
SIMILARITY_THRESHOLD = 0.4

# Embedding
EMBED_MODEL_NAME = "BAAI/bge-small-en-v1.5"

# LLM provider
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")

# Groq LLM config
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "openai/gpt-oss-120b"
