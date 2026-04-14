"""
repositories/borrow_repository.py — CRUD операции для модели BorrowRecord.

Также содержит бизнес-логику выдачи/возврата книги.
"""

from datetime import datetime

from sqlalchemy.orm import Session

from models.borrow_record import BorrowRecord
from models.book import Book


class BorrowRepository:
    """Репозиторий для работы с записями об аренде книг."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def borrow_book(self, user_id: int, book_id: int) -> BorrowRecord | None:
        """Выдаёт книгу пользователю. Возвращает None если книга недоступна."""
        book = self.session.get(Book, book_id)
        if book is None or not book.is_available:
            return None

        # Помечаем книгу как недоступную
        book.is_available = False

        record = BorrowRecord(user_id=user_id, book_id=book_id)
        self.session.add(record)
        self.session.flush()
        return record

    def return_book(self, record_id: int) -> BorrowRecord | None:
        """Фиксирует возврат книги. Возвращает None если запись не найдена."""
        record = self.session.get(BorrowRecord, record_id)
        if record is None or record.is_returned:
            return None

        record.is_returned = True
        record.returned_at = datetime.utcnow()

        # Делаем книгу снова доступной
        book = self.session.get(Book, record.book_id)
        if book:
            book.is_available = True

        self.session.flush()
        return record

    def get_active_borrows(self) -> list[BorrowRecord]:
        """Возвращает все активные (невозвращённые) записи об аренде."""
        return (
            self.session.query(BorrowRecord)
            .filter(BorrowRecord.is_returned == False)  # noqa: E712
            .all()
        )

    def get_user_history(self, user_id: int) -> list[BorrowRecord]:
        """Возвращает всю историю аренды для конкретного пользователя."""
        return (
            self.session.query(BorrowRecord)
            .filter(BorrowRecord.user_id == user_id)
            .order_by(BorrowRecord.borrowed_at.desc())
            .all()
        )

    def get_all(self) -> list[BorrowRecord]:
        """Возвращает все записи об аренде."""
        return self.session.query(BorrowRecord).all()
