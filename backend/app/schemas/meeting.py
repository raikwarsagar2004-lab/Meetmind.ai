from pydantic import BaseModel


class MeetingCreate(BaseModel):
    title: str
    raw_text: str


class MeetingResponse(BaseModel):
    id: int
    title: str
    raw_text: str

    model_config = {
        "from_attributes": True
    }

class UploadResponse(BaseModel):
    id: int
    title: str
    status: str