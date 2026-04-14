"""
repositories/book_repository.py — CRUD операции для модели Book.
"""

from sqlalchemy.orm import Session

from models.book import Book


class BookRepository:
    """Репозиторий для работы с книгами в БД."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(
        self,
        title: str,
        author_id: int,
        year: int | None = None,
        isbn: str | None = None,
    ) -> Book:
        """Создаёт новую книгу."""
        book = Book(title=title, author_id=author_id, year=year, isbn=isbn)
        self.session.add(book)
        self.session.flush()
        return book

    def get_by_id(self, book_id: int) -> Book | None:
        """Возвращает книгу по ID."""
        return self.session.get(Book, book_id)

    def get_all(self) -> list[Book]:
        """Возвращает список всех книг."""
        return self.session.query(Book).all()

    def get_available(self) -> list[Book]:
        """Возвращает только доступные для выдачи книги."""
        return self.session.query(Book).filter(Book.is_available == True).all()  # noqa: E712

    def get_by_author(self, author_id: int) -> list[Book]:
        """Возвращает все книги конкретного автора."""
        return self.session.query(Book).filter(Book.author_id == author_id).all()

    def update(self, book_id: int, **kwargs) -> Book | None:
        """Обновляет поля книги по ID."""
        book = self.get_by_id(book_id)
        if book is None:
            return None

        allowed_fields = {"title", "year", "isbn", "is_available"}
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(book, field, value)

        self.session.flush()
        return book

    def delete(self, book_id: int) -> bool:
        """Удаляет книгу по ID. Возвращает True если удалена."""
        book = self.get_by_id(book_id)
        if book is None:
            return False
        self.session.delete(book)
        self.session.flush()
        return True
