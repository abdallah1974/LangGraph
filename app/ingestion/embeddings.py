from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingService:

    def __init__(self):

        print("Loading multilingual-e5-small...")

        self.embeddings = HuggingFaceEmbeddings(
            model_name="intfloat/multilingual-e5-small",
            model_kwargs={
                "device": "cpu",
            },
            encode_kwargs={
                "normalize_embeddings": True,
            },
        )

        print("multilingual-e5-small loaded.")

    def get_embeddings(self):
        return self.embeddings


@lru_cache(maxsize=1)
def get_embedding_service():

    return EmbeddingService()