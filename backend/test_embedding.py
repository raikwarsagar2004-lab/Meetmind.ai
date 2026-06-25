from app.services.embedding import EmbeddingService


embedding = EmbeddingService.generate_embedding(
    "MeetMind is an AI Meeting Assistant."
)

print(type(embedding))

print(len(embedding))

print(embedding[:10])