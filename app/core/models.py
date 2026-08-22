import os
from functools import lru_cache

from dotenv import load_dotenv
from sentence_transformers import CrossEncoder

load_dotenv()

# NOTE: The actual embedding model used throughout the app lives in
# app/ingestion/embeddings.py (intfloat/multilingual-e5-small).
# A second, unused embedding model definition (all-MiniLM-L6-v2)
# used to live here and was never called — removed to avoid confusion
# about which embedding model is actually in use.


@lru_cache(maxsize=1)
def get_reranker_model():

    print("Loading reranker model...")

    return CrossEncoder(
     "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )