"""
database.py — настройка подключения к базе данных SQLite через SQLAlchemy.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# SQLite database file will be created in the project root
DATABASE_URL = "sqlite:///library.db"

# Create engine — синхронный, для учебного проекта ок
engine = create_engine(
    DATABASE_URL,
    echo=True,  # будет показывать SQL запросы в консоли (удобно для дебага)
    connect_args={"check_same_thread": False},  # нужно для SQLite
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
    # Импортируем модели чтобы Base знал о них
    from models import author, book, user, borrow_record  # noqa: F401
    Base.metadata.create_all(bind=engine)
    print("[OK] Database tables created successfully!")
