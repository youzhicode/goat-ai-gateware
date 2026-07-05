from sqlalchemy import Column, BigInteger, String, Numeric, SmallInteger, DateTime, func, Integer
from app.db.base import Base


class ModelPrice(Base):
    __tablename__ = "model_price"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="主键ID")
    vendor = Column(String(32), nullable=False, comment="厂商标识 deepseek/openai等")
    model_name = Column(String(128), nullable=False, comment="模型名称 gpt-3.5/deepseek-chat")
    prompt_price = Column(Numeric(12, 8), nullable=False, default=0, comment="输入单价 / 每千token")
    completion_price = Column(Numeric(12, 8), nullable=False, default=0, comment="输出单价 / 每千token")
    max_output_tokens = Column(Integer, nullable=False, default=2048, comment="全局单次最大输出token限制")
    status = Column(SmallInteger, default=1, nullable=False, comment="0停用 1启用")
    remark = Column(String(512), nullable=True, default="", comment="备注")