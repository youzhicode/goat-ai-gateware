from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.view_config import ViewConfig
from app.models.sql_template import SqlTemplate
from app.enum import ViewStatusEnum

def get_view(db: Session, view_id: str, version: int) -> ViewConfig | None:
    """
    获取视图配置
    """
    stmt = (
        select(ViewConfig)
        .filter(ViewConfig.view_id == view_id)
        .filter(ViewConfig.version == version)
        .filter(ViewConfig.status == ViewStatusEnum.ENABLE)
    )
    return db.scalar(stmt)

def get_sql(db: Session, query_id: str, version: int) -> SqlTemplate | None:
    """
    获取查询语句
    """
    stmt = (
        db.query(SqlTemplate)
        .filter(SqlTemplate.query_id == query_id)
        .filter(SqlTemplate.version == version)
    )
    return db.scalar(stmt)