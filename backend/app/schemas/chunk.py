from pydantic import BaseModel


class ChunkResponse(BaseModel):
    id: int
    meeting_id: int
    chunk_index: int
    text: str

    model_config = {
        "from_attributes": True
    }