from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db

from app.models.chunk import Chunk
from app.models.meeting import Meeting
from app.models.user import User

from app.schemas.meeting import (
    MeetingCreate,
    MeetingResponse,
    UploadResponse,
)

from app.services.chunking import ChunkingService
from app.services.file_parser import FileParserService


router = APIRouter()


# -------------------------
# Create Meeting (Manual)
# -------------------------
@router.post(
    "/",
    response_model=MeetingResponse,
)
async def create_meeting(
    meeting: MeetingCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):

    db_meeting = Meeting(
        title=meeting.title,
        raw_text=meeting.raw_text,
        user_id=current_user.id,
    )

    db.add(db_meeting)

    await db.commit()
    await db.refresh(db_meeting)

    return db_meeting


# -------------------------
# List User Meetings
# -------------------------
@router.get(
    "/",
    response_model=list[MeetingResponse],
)
async def list_meetings(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):

    result = await db.execute(
        select(Meeting).where(
            Meeting.user_id == current_user.id
        )
    )

    return result.scalars().all()


# -------------------------
# Get Single Meeting
# -------------------------
@router.get(
    "/{meeting_id}",
    response_model=MeetingResponse,
)
async def get_meeting(
    meeting_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):

    result = await db.execute(
        select(Meeting).where(
            Meeting.id == meeting_id,
            Meeting.user_id == current_user.id,
        )
    )

    meeting = result.scalar_one_or_none()

    if meeting is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting not found",
        )

    return meeting


# -------------------------
# Upload Transcript
# -------------------------
@router.post(
    "/upload",
    response_model=UploadResponse,
)
async def upload_meeting(
    title: str = Form(...),
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Upload a transcript file.

    Current Flow

    Upload
        ↓
    Parse File
        ↓
    Create Meeting
        ↓
    Chunk Transcript
        ↓
    Store Chunks
    """

    # Parse uploaded file
    transcript_text = await FileParserService.parse(file)

    # Create meeting
    meeting = Meeting(
        title=title,
        raw_text=transcript_text,
        user_id=current_user.id,
    )

    db.add(meeting)

    # Generates meeting.id without committing
    await db.flush()

    # Split transcript into chunks
    chunk_texts = ChunkingService.chunk_text(
        transcript_text
    )

    # Store chunks
    for index, chunk_text in enumerate(chunk_texts):

        chunk = Chunk(
            meeting_id=meeting.id,
            chunk_index=index,
            text=chunk_text,
        )

        db.add(chunk)

    # Commit everything together
    await db.commit()

    await db.refresh(meeting)

    return UploadResponse(
        id=meeting.id,
        title=meeting.title,
        status="uploaded",
    )