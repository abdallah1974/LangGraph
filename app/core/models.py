import os
from functools import lru_cache

from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from sentence_transformers import CrossEncoder

load_dotenv()


@lru_cache(maxsize=1)
def get_embedding_model():

    print("Loading embedding model...")

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


@lru_cache(maxsize=1)
def get_reranker_model():

    print("Loading reranker model...")

    return CrossEncoder(
     "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )