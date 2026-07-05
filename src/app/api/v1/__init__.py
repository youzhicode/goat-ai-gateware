from app.api.v1.auth import router as auth_router
from app.api.v1.models import router as model_router
from app.api.v1.chat import router as chat_router
from fastapi import APIRouter

api_v1 = APIRouter()

api_v1.include_router(auth_router, prefix="/auth", tags=["客户端验证"])

models_v1 = APIRouter()
models_v1.include_router(model_router,tags=["models"])

chat_v1 = APIRouter()
chat_v1.include_router(chat_router, tags=["chat"])