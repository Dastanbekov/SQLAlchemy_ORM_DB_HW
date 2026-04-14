"""
database.py — настройка подключения к базе данных SQLite через SQLAlchemy.

Домен: Blog / Social Network
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# SQLite database file will be created in the project root
DATABASE_URL = "sqlite:///blog.db"

# echo=True — логирование SQL-запросов (Bonus: SQL logging)
engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False},
)

# Фабрика сессий
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


class Base(DeclarativeBase):
    """Базовый класс для всех ORM-моделей."""
    pass


def get_session():
    """Контекстный менеджер для работы с сессией БД."""
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def init_db():
    """Создаёт все таблицы в БД если их нет."""
    # Порядок важен: associations — первым (нет зависимостей от других моделей)
    from models import associations          # noqa: F401  — junction table post_tags
    from models import user                  # noqa: F401
    from models import profile               # noqa: F401  — 1:1 с User
    from models import post                  # noqa: F401  — 1:N с User
    from models import tag                   # noqa: F401  — N:N с Post
    from models import comment               # noqa: F401  — 1:N с Post и User

    Base.metadata.create_all(bind=engine)
    print("[OK] All tables created successfully!")
