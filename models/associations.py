"""
models/associations.py — промежуточная таблица для связи Many-to-Many.

Post ↔ Tag (N:N)
Определяется первой, чтобы Post и Tag могли на неё ссылаться.
"""

from sqlalchemy import Table, Column, Integer, ForeignKey

from database import Base

# Явная junction-таблица — стандарт для M:N в SQLAlchemy
post_tags = Table(
    "post_tags",
    Base.metadata,
    Column("post_id", Integer, ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True),
    Column("tag_id",  Integer, ForeignKey("tags.id",  ondelete="CASCADE"), primary_key=True),
)
