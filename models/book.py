"""
models/book.py — модель Книга.

Книга принадлежит одному автору (Many-to-One с Author).
Книга может быть одолжена несколько раз (One-to-Many с BorrowRecord).
"""

from datetime import datetime

from sqlalchemy import String, Integer, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Book(Base):
    """ORM модель для таблицы books."""

    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    isbn: Mapped[str | None] = mapped_column(String(20), unique=True, nullable=True)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    # Внешний ключ к Author
    author_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("authors.id"), nullable=False
    )

    # Связь: книга -> её автор
    author: Mapped["Author"] = relationship("Author", back_populates="books")  # noqa: F821

    # Связь: книга -> записи об аренде
    borrow_records: Mapped[list["BorrowRecord"]] = relationship(  # noqa: F821
        "BorrowRecord", back_populates="book", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Book id={self.id} title='{self.title}' available={self.is_available}>"
