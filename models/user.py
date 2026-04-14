"""
models/user.py — модель Пользователь.

Связи:
  1:1  User → Profile    (у каждого пользователя один профиль)
  1:N  User → Post       (пользователь пишет много постов)
  1:N  User → Comment    (пользователь оставляет много комментариев)

Bonus: уникальные ограничения на username и email.
"""

from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from database import Base


class User(Base):
    """ORM-модель таблицы users."""

    __tablename__ = "users"

    id:         Mapped[int]      = mapped_column(primary_key=True, autoincrement=True)
    username:   Mapped[str]      = mapped_column(String(60),  unique=True, nullable=False)
    email:      Mapped[str]      = mapped_column(String(200), unique=True, nullable=False)
    # Хранятся только хэши паролей (в реальном проекте — bcrypt)
    password_hash: Mapped[str]   = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    # ── Relationship 1:1 ──
    profile: Mapped["Profile"] = relationship(  # noqa: F821
        "Profile",
        back_populates="user",
        uselist=False,          # <-- делает связь 1:1
        cascade="all, delete-orphan",
    )

    # ── Relationship 1:N ──
    posts:    Mapped[list["Post"]]    = relationship("Post",    back_populates="author", cascade="all, delete-orphan")  # noqa: F821
    comments: Mapped[list["Comment"]] = relationship("Comment", back_populates="author", cascade="all, delete-orphan")  # noqa: F821

    # ── Bonus: Validation ──
    @validates("email")
    def validate_email(self, _key: str, value: str) -> str:
        """Простая проверка формата email."""
        if "@" not in value or "." not in value.split("@")[-1]:
            raise ValueError(f"Invalid email format: {value!r}")
        return value.lower().strip()

    @validates("username")
    def validate_username(self, _key: str, value: str) -> str:
        """Username должен быть минимум 3 символа и без пробелов."""
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Username must be at least 3 characters long.")
        if " " in value:
            raise ValueError("Username must not contain spaces.")
        return value.lower()

    def __repr__(self) -> str:
        return f"<User id={self.id} username='{self.username}'>"
