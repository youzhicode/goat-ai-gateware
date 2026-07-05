from app.db.base import Base
from sqlalchemy import Column, Integer, String, Numeric, BigInteger, SmallInteger

class Tenant(Base):
    __tablename__ = "tenant"

    id = Column(BigInteger, primary_key=True, autoincrement=True, comment="租户自增ID")
    user_token = Column(String(128), unique=True, nullable=False, comment="客户端调用凭证，唯一")
    name = Column(String(64), nullable=False, comment="租户名称/备注")

    # 【新增】租户自助后台登录账号密码
    login_account = Column(String(64), unique=True, nullable=True, comment="租户自助前台登录账号")
    login_pwd_hash = Column(String(256), nullable=True, comment="加密登录密码")

    # 预算上限
    daily_balance = Column(Numeric(10, 4), default=0.0000, nullable=False, comment="日可用预算")
    monthly_balance = Column(Numeric(10, 4), default=0.0000, nullable=False, comment="月可用预算")

    # 已消耗金额
    daily_cost = Column(Numeric(10, 4), default=0.0000, nullable=False, comment="今日已消耗金额")
    monthly_cost = Column(Numeric(10, 4), default=0.0000, nullable=False, comment="本月已消耗金额")
    total_cost = Column(Numeric(12, 4), default=0.0000, nullable=False, comment="累计总消耗")

    # 限流配置
    max_qps = Column(Integer, default=10, nullable=False, comment="每秒最大并发请求")
    max_daily_request = Column(Integer, default=10000, nullable=False, comment="单日最大请求次数")

    # 状态标记
    is_arrears = Column(SmallInteger, default=0, nullable=False, comment="是否欠费 0否 1是")
    status = Column(SmallInteger, default=1, nullable=False, comment="状态 0禁用 1正常")