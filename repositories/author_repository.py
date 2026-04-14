"""
repositories/author_repository.py — CRUD операции для модели Author.
"""

from sqlalchemy.orm import Session

from models.author import Author


class AuthorRepository:
    """Репозиторий для работы с авторами в БД."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, name: str, bio: str | None = None, born_year: int | None = None) -> Author:
        """Создаёт нового автора."""
        author = Author(name=name, bio=bio, born_year=born_year)
        self.session.add(author)
        self.session.flush()  # получаем id без commit
        return author

    def get_by_id(self, author_id: int) -> Author | None:
        """Возвращает автора по ID."""
        return self.session.get(Author, author_id)

    def get_all(self) -> list[Author]:
        """Возвращает список всех авторов."""
        return self.session.query(Author).all()

    def update(self, author_id: int, **kwargs) -> Author | None:
        """Обновляет поля автора по ID."""
        author = self.get_by_id(author_id)
        if author is None:
            return None

        allowed_fields = {"name", "bio", "born_year"}
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(author, field, value)

        self.session.flush()
        return author

    def delete(self, author_id: int) -> bool:
        """Удаляет автора по ID. Возвращает True если удалён."""
        author = self.get_by_id(author_id)
        if author is None:
            return False
        self.session.delete(author)
        self.session.flush()
        return True
