from app.core.models import get_embedding_model


class EmbeddingService:

    def __init__(self):

        self.embeddings = get_embedding_model()

    def get_embeddings(self):

        return self.embeddings