from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models.vendor_key import VendorKey
from app.core.adapter.deepseek_adapter import DeepSeekAdapter
from sqlalchemy import select

router = APIRouter()


@router.get("/models")
async def list_models(
    db: AsyncSession = Depends(get_db)
):
    # 简易逻辑：取第一条启用的DeepSeek密钥，后续可做负载均衡
    stmt = select(VendorKey).where(VendorKey.vendor == "deepseek", VendorKey.status == 1).limit(1)
    res = await db.execute(stmt)
    vendor_key = res.scalar_one_or_none()
    if not vendor_key:
        raise HTTPException(status_code=500, detail="暂无可用DeepSeek密钥")

    adapter = DeepSeekAdapter(base_url=vendor_key.base_url, api_key=vendor_key.api_key)
    return await adapter.list_models()