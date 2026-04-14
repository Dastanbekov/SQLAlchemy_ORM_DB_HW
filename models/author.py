"""
models/author.py — модель Автор.

Один автор может написать много книг (One-to-Many с Book).
"""

from datetime import datetime

from sqlalchemy import String, Text, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Author(Base):
    """ORM модель для таблицы authors."""

    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)
    born_year: Mapped[int | None] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    # Один автор -> много книг
    books: Mapped[list["Book"]] = relationship(  # noqa: F821
        "Book", back_populates="author", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Author id={self.id} name='{self.name}'>"
