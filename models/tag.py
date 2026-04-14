"""
models/tag.py — модель Тег.

Связь: Many-to-Many с Post через таблицу post_tags.
Bonus: уникальные ограничения на name и slug.
"""

from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from models.associations import post_tags


class Tag(Base):
    """ORM-модель таблицы tags."""

    __tablename__ = "tags"

    id:         Mapped[int]      = mapped_column(primary_key=True, autoincrement=True)
    name:       Mapped[str]      = mapped_column(String(80),  unique=True, nullable=False)
    slug:       Mapped[str]      = mapped_column(String(80),  unique=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    # ── Relationship N:N ──
    posts: Mapped[list["Post"]] = relationship(  # noqa: F821
        "Post",
        secondary=post_tags,
        back_populates="tags",
    )

    def __repr__(self) -> str:
        return f"<Tag id={self.id} name='{self.name}'>"
