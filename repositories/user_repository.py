"""
repositories/user_repository.py — CRUD операции для модели User.
"""

from sqlalchemy.orm import Session

from models.user import User


class UserRepository:
    """Репозиторий для работы с пользователями библиотеки."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, name: str, email: str, phone: str | None = None) -> User:
        """Создаёт нового пользователя."""
        user = User(name=name, email=email, phone=phone)
        self.session.add(user)
        self.session.flush()
        return user

    def get_by_id(self, user_id: int) -> User | None:
        """Возвращает пользователя по ID."""
        return self.session.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        """Возвращает пользователя по email."""
        return self.session.query(User).filter(User.email == email).first()

    def get_all(self) -> list[User]:
        """Возвращает список всех пользователей."""
        return self.session.query(User).all()

    def update(self, user_id: int, **kwargs) -> User | None:
        """Обновляет поля пользователя по ID."""
        user = self.get_by_id(user_id)
        if user is None:
            return None

        allowed_fields = {"name", "email", "phone"}
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(user, field, value)

        self.session.flush()
        return user

    def delete(self, user_id: int) -> bool:
        """Удаляет пользователя по ID. Возвращает True если удалён."""
        user = self.get_by_id(user_id)
        if user is None:
            return False
        self.session.delete(user)
        self.session.flush()
        return True
