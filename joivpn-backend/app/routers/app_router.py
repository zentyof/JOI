from fastapi import APIRouter

router = APIRouter()

@router.get("/version")
async def get_app_version():
    return {"ios": "1.0.0", "android": "1.0.0"}