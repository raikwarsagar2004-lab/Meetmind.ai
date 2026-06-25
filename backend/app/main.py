from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1 import auth
from app.api.v1 import meetings
from app.api.v1 import query
from app.api.v1 import extractions

from app.db.session import engine
from app.db.base import Base

from app.models.chunk import Chunk
from app.models.user import User
from app.models.meeting import Meeting


@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield


app = FastAPI(
    title="MeetMind",
    lifespan=lifespan
)

app.include_router(
    auth.router,
    prefix="/api/v1/auth",
    tags=["auth"]
)

app.include_router(
    meetings.router,
    prefix="/api/v1/meetings",
    tags=["meetings"]
)

app.include_router(
    query.router,
    prefix="/api/v1/query",
    tags=["query"]
)

app.include_router(
    extractions.router,
    prefix="/api/v1/extractions",
    tags=["extractions"]
)


@app.get("/")
async def root():
    return {"message": "Welcome to MeetMind API"}