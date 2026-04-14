"""
models/comment.py — модель Комментарий.

Связи:
  N:1  Comment → Post  (комментарий к посту)
  N:1  Comment → User  (автор комментария)
"""

from datetime import datetime

from sqlalchemy import Text, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Comment(Base):
    """ORM-модель таблицы comments."""

    __tablename__ = "comments"

    id:         Mapped[int]      = mapped_column(primary_key=True, autoincrement=True)
    post_id:    Mapped[int]      = mapped_column(
        Integer, ForeignKey("posts.id", ondelete="CASCADE"), nullable=False
    )
    user_id:    Mapped[int]      = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    content:    Mapped[str]      = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    # ── Relationships ──
    post:   Mapped["Post"] = relationship("Post", back_populates="comments")  # noqa: F821
    author: Mapped["User"] = relationship("User", back_populates="comments")  # noqa: F821

    def __repr__(self) -> str:
        return f"<Comment id={self.id} post_id={self.post_id} user_id={self.user_id}>"
