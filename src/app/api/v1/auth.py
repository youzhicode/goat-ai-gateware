from fastapi import APIRouter
from app.schemas.auth import AppLoginReq
from app.utils.logger import log

router = APIRouter()

@router.post("/login")
def login(login_req: AppLoginReq):
    log.info(login_req)
    pass