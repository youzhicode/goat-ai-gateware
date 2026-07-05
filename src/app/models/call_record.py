from sqlalchemy import Column, BigInteger, String, Numeric, Integer, SmallInteger, DateTime, func
from app.db.base import Base


class CallRecord(Base):
    __tablename__ = "call_record"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="自增主键")
    tenant_id = Column(BigInteger, nullable=False, comment="租户ID，关联tenant表")
    vendor_key_id = Column(BigInteger, nullable=False, comment="厂商密钥ID，关联vendor_key表")
    vendor = Column(String(32), nullable=False, comment="厂商标识 deepseek")
    model_name = Column(String(128), nullable=False, comment="调用模型名称")

    prompt_tokens = Column(Integer, nullable=False, default=0, comment="输入token数量")
    completion_tokens = Column(Integer, nullable=False, default=0, comment="输出token数量")
    total_tokens = Column(Integer, nullable=False, default=0, comment="总token")
    cost = Column(Numeric(12, 4), nullable=False, default=0.0000, comment="本次消耗金额")

    is_stream = Column(SmallInteger, nullable=False, default=0, comment="0非流式 1流式")
    request_ip = Column(String(64), nullable=True, comment="客户端请求IP")
    request_id = Column(String(128), nullable=True, comment="请求唯一追踪ID")
    status = Column(SmallInteger, nullable=False, default=1, comment="1成功 0失败")