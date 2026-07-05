import aiohttp
from typing import Dict, AsyncGenerator, Union
from .base import BaseAdapter


class DeepSeekAdapter(BaseAdapter):
    async def chat_completions(self, request_data: Dict, stream: bool) -> Union[Dict, AsyncGenerator[bytes, None]]:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        url = f"{self.base_url}/v1/chat/completions"
        timeout = aiohttp.ClientTimeout(total=120)

        if not stream:
            # 非流式，直接返回字典
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.post(url, json=request_data, headers=headers) as resp:
                    resp.raise_for_status()
                    return await resp.json()

        # 流式：嵌套子生成器，无return带值
        async def stream_generator() -> AsyncGenerator[bytes, None]:
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.post(url, json=request_data, headers=headers) as resp:
                    resp.raise_for_status()
                    async for chunk in resp.content.iter_chunked(1024):
                        yield chunk

        return stream_generator()

    def parse_usage(self, resp_data: Dict) -> Dict:
        usage = resp_data.get("usage", {})
        return {
            "prompt_tokens": usage.get("prompt_tokens", 0),
            "completion_tokens": usage.get("completion_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0)
        }

    async def list_models(self) -> Dict:
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        url = f"{self.base_url}/v1/models"
        timeout = aiohttp.ClientTimeout(total=120)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, headers=headers) as resp:
                resp.raise_for_status()
                return await resp.json()