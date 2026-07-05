from abc import ABC, abstractmethod
from typing import Dict, AsyncGenerator, Optional


class BaseAdapter(ABC):
    base_url: str
    api_key: str

    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key

    @abstractmethod
    async def chat_completions(self, request_data: Dict, stream: bool) -> Optional[Dict | AsyncGenerator]:
        """
        对话请求转发
        :param request_data: 标准化请求体
        :param stream: 是否流式
        :return: 非流式返回dict，流式返回异步生成器
        """
        pass

    @abstractmethod
    def parse_usage(self, resp_data: Dict) -> Dict:
        """提取 usage: prompt_tokens, completion_tokens, total_tokens"""
        pass

    @abstractmethod
    async def list_models(self) -> Dict:
        """获取模型列表 /v1/models"""
        pass