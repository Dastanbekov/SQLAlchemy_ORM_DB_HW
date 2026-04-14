"""
models/profile.py — модель Профиль пользователя.

Связь: One-to-One с User.
У каждого User есть ровно один Profile — uselist=False в User.
user_id — UNIQUE, что гарантирует 1:1 на уровне БД.
"""

from sqlalchemy import String, Text, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Profile(Base):
    """ORM-модель таблицы profiles."""

    __tablename__ = "profiles"

    id:         Mapped[int]       = mapped_column(primary_key=True, autoincrement=True)
    # UNIQUE FK — гарантирует 1:1 на уровне базы данных
    user_id:    Mapped[int]       = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    bio:        Mapped[str | None] = mapped_column(Text,       nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    website:    Mapped[str | None] = mapped_column(String(300), nullable=True)
    location:   Mapped[str | None] = mapped_column(String(150), nullable=True)

    # ── Relationship 1:1 (обратная сторона) ──
    user: Mapped["User"] = relationship("User", back_populates="profile")  # noqa: F821

    def __repr__(self) -> str:
        return f"<Profile user_id={self.user_id} location='{self.location}'>"
