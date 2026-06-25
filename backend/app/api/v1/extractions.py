from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def meetings_root():
    return {"message": "Meetings router working"}