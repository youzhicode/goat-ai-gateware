from app.api.v1.auth import router as auth_router
from fastapi import APIRouter

api_v1 = APIRouter()

api_v1.include_router(auth_router, prefix="/auth", tags=["客户端验证"])