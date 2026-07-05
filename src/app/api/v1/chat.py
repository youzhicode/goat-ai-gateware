import json
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models.vendor_key import VendorKey
from app.core.adapter.deepseek_adapter import DeepSeekAdapter
from sqlalchemy import select

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/completions")
async def chat_completions(
    body: dict,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    stream = body.get("stream", False)

    # 1. 选取可用DeepSeek密钥（V1.0简化，只取第一条）
    stmt = select(VendorKey).where(VendorKey.vendor == "deepseek", VendorKey.status == 1).limit(1)
    res = await db.execute(stmt)
    vendor_key = res.scalar_one_or_none()
    if not vendor_key:
        raise HTTPException(status_code=500, detail="无可用厂商密钥")

    adapter = DeepSeekAdapter(vendor_key.base_url, vendor_key.api_key)

    # 2. 流式SSE
    if stream:
        async def stream_generator():
            async for chunk in adapter.chat_completions(body, stream=True):
                yield chunk

        return StreamingResponse(
            stream_generator(),
            media_type="text/event-stream"
        )

    # 3. 非流式，同步获取完整响应，提取usage做计费
    resp_data = await adapter.chat_completions(body, stream=False)
    usage = adapter.parse_usage(resp_data)

    # TODO 后置计费逻辑：
    # background_tasks.add_task(save_call_record, tenant_id, vendor_key.id, usage, resp_data["model"])

    return resp_data