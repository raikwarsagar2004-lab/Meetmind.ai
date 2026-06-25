class ChunkingService:
    """
    Simple character-based chunker.

    This will later become a token-aware chunker.
    """

    CHUNK_SIZE = 1000

    @classmethod
    def chunk_text(
        cls,
        text: str,
    ) -> list[str]:

        chunks = []

        for i in range(
            0,
            len(text),
            cls.CHUNK_SIZE,
        ):
            chunks.append(
                text[
                    i:i + cls.CHUNK_SIZE
                ]
            )

        return chunks