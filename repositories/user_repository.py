"""
repositories/user_repository.py — CRUD + bonus-операции для модели User.

Bonus:
  - get_or_create: возвращает существующего или создаёт нового
  - Уникальность email/username контролируется на уровне модели и БД
"""

from sqlalchemy.orm import Session

from models.user import User
from models.profile import Profile


class UserRepository:
    """CRUD-репозиторий для работы с пользователями."""

    def __init__(self, session: Session) -> None:
        self.session = session

    # ── CREATE ────────────────────────────────────────────────────────
    def create(
        self,
        username: str,
        email: str,
        password_hash: str,
        bio: str | None = None,
        location: str | None = None,
    ) -> User:
        """Создаёт нового пользователя вместе с профилем (1:1)."""
        user = User(username=username, email=email, password_hash=password_hash)
        # Сразу создаём Profile (1:1) — они неразделимы
        user.profile = Profile(bio=bio, location=location)
        self.session.add(user)
        self.session.flush()
        return user

    # ── READ ──────────────────────────────────────────────────────────
    def get_by_id(self, user_id: int) -> User | None:
        """Поиск по ID."""
        return self.session.get(User, user_id)

    def get_by_username(self, username: str) -> User | None:
        """Поиск по username (Bonus: поиск по другому полю)."""
        return self.session.query(User).filter(User.username == username.lower()).first()

    def get_by_email(self, email: str) -> User | None:
        """Поиск по email."""
        return self.session.query(User).filter(User.email == email.lower().strip()).first()

    def get_all(self) -> list[User]:
        """Список всех пользователей."""
        return self.session.query(User).all()

    # ── UPDATE ────────────────────────────────────────────────────────
    def update(self, user_id: int, **kwargs) -> User | None:
        """Обновляет поля пользователя и/или его профиля."""
        user = self.get_by_id(user_id)
        if user is None:
            return None

        user_fields    = {"username", "email", "password_hash"}
        profile_fields = {"bio", "avatar_url", "website", "location"}

        for field, value in kwargs.items():
            if field in user_fields:
                setattr(user, field, value)
            elif field in profile_fields and user.profile:
                setattr(user.profile, field, value)

        self.session.flush()
        return user

    # ── DELETE ────────────────────────────────────────────────────────
    def delete(self, user_id: int) -> bool:
        """Удаляет пользователя по ID (каскадно удаляет профиль, посты, комментарии)."""
        user = self.get_by_id(user_id)
        if user is None:
            return False
        self.session.delete(user)
        self.session.flush()
        return True

    # ── BONUS: get_or_create ──────────────────────────────────────────
    def get_or_create(
        self,
        username: str,
        email: str,
        password_hash: str = "hashed_default",
    ) -> tuple[User, bool]:
        """
        Возвращает (user, created).
        created=True — если пользователь был создан новый.
        created=False — если уже существовал.
        """
        user = self.get_by_email(email)
        if user:
            return user, False
        user = self.create(username=username, email=email, password_hash=password_hash)
        return user, True
