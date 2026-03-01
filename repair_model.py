from sentence_transformers import SentenceTransformer
import shutil
import os

model_name = "sentence-transformers/all-MiniLM-L6-v2"
print(f"Attempting to download/verify model: {model_name}")

try:
    model = SentenceTransformer(model_name)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    print("Attempting to force download...")
    # Sometimes clearing the cache helps if it's corrupted
    # But let's try to just use trust_remote_code or similar if applicable
    # Actually, let's just try to load it with a specific cache folder to avoid the corrupted one
    local_cache = "./model_cache"
    os.makedirs(local_cache, exist_ok=True)
    try:
        model = SentenceTransformer(model_name, cache_folder=local_cache)
        print(f"Model loaded successfully in {local_cache}!")
    except Exception as e2:
        print(f"Failed again: {e2}")
