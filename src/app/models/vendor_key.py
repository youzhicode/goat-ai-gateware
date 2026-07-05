from sqlalchemy import Column, BigInteger, String, SmallInteger, Integer, DateTime, func
from app.db.base import Base


class VendorKey(Base):
    __tablename__ = "vendor_key"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="主键ID")
    vendor = Column(String(32), nullable=False, comment="厂商标识，如deepseek")
    api_key = Column(String(256), nullable=False, comment="厂商API密钥")
    base_url = Column(String(512), nullable=False, comment="厂商接口地址")
    weight = Column(Integer, default=1, nullable=False, comment="负载权重，多key分流用")
    status = Column(SmallInteger, default=1, nullable=False, comment="0禁用 1正常")
    remark = Column(String(512), default="", nullable=True, comment="备注说明")