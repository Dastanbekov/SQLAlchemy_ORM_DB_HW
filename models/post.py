"""
models/post.py — модель Пост.

Связи:
  N:1  Post → User   (автор поста)
  N:N  Post ↔ Tag    (теги через post_tags)
  1:N  Post → Comment (комментарии к посту)
"""

from datetime import datetime

from sqlalchemy import String, Text, Integer, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from models.associations import post_tags


class Post(Base):
    """ORM-модель таблицы posts."""

    __tablename__ = "posts"

    id:           Mapped[int]      = mapped_column(primary_key=True, autoincrement=True)
    user_id:      Mapped[int]      = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    title:        Mapped[str]      = mapped_column(String(300), nullable=False)
    content:      Mapped[str]      = mapped_column(Text,        nullable=False)
    is_published: Mapped[bool]     = mapped_column(Boolean, default=False, nullable=False)
    created_at:   Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at:   Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    # ── Relationship N:1 (автор) ──
    author: Mapped["User"] = relationship("User", back_populates="posts")  # noqa: F821

    # ── Relationship N:N (теги) ──
    tags: Mapped[list["Tag"]] = relationship(  # noqa: F821
        "Tag",
        secondary=post_tags,
        back_populates="posts",
    )

    # ── Relationship 1:N (комментарии) ──
    comments: Mapped[list["Comment"]] = relationship(  # noqa: F821
        "Comment",
        back_populates="post",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Post id={self.id} title='{self.title[:30]}' published={self.is_published}>"
