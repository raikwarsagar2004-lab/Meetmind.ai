from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """
    Local embedding model.

    Loads once and is reused for every request.
    """

    MODEL_NAME = "BAAI/bge-small-en-v1.5"

    model = SentenceTransformer(MODEL_NAME)

    @classmethod
    def generate_embedding(
        cls,
        text: str,
    ) -> list[float]:

        embedding = cls.model.encode(
            text,
            normalize_embeddings=True,
        )

        return embedding.tolist()