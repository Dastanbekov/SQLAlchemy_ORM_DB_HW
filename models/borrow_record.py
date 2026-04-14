"""
models/borrow_record.py — модель Запись об аренде книги.

Связывает Пользователя и Книгу (Many-to-Many через явную таблицу).
Хранит даты выдачи и возврата.
"""

from datetime import datetime

from sqlalchemy import Integer, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class BorrowRecord(Base):
    """ORM модель для таблицы borrow_records."""

    __tablename__ = "borrow_records"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # Внешние ключи
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id"), nullable=False
    )
    book_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("books.id"), nullable=False
    )

    borrowed_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
    returned_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    is_returned: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    # Связи
    user: Mapped["User"] = relationship("User", back_populates="borrow_records")  # noqa: F821
    book: Mapped["Book"] = relationship("Book", back_populates="borrow_records")  # noqa: F821

    def __repr__(self) -> str:
        return (
            f"<BorrowRecord id={self.id} user_id={self.user_id} "
            f"book_id={self.book_id} returned={self.is_returned}>"
        )
