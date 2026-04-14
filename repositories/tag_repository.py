"""
repositories/tag_repository.py — CRUD + get_or_create для модели Tag.

Bonus: get_or_create — идемпотентное создание тега.
"""

from sqlalchemy.orm import Session

from models.tag import Tag


class TagRepository:
    """Репозиторий для работы с тегами."""

    def __init__(self, session: Session) -> None:
        self.session = session

    # ── CREATE ────────────────────────────────────────────────────────
    def create(self, name: str, slug: str) -> Tag:
        """Создаёт новый тег."""
        tag = Tag(name=name, slug=slug)
        self.session.add(tag)
        self.session.flush()
        return tag

    # ── READ ──────────────────────────────────────────────────────────
    def get_by_id(self, tag_id: int) -> Tag | None:
        """Поиск по ID."""
        return self.session.get(Tag, tag_id)

    def get_by_name(self, name: str) -> Tag | None:
        """Поиск по имени тега."""
        return self.session.query(Tag).filter(Tag.name == name).first()

    def get_by_slug(self, slug: str) -> Tag | None:
        """Поиск по slug."""
        return self.session.query(Tag).filter(Tag.slug == slug).first()

    def get_all(self) -> list[Tag]:
        """Список всех тегов."""
        return self.session.query(Tag).all()

    # ── UPDATE ────────────────────────────────────────────────────────
    def update(self, tag_id: int, **kwargs) -> Tag | None:
        """Обновляет поля тега."""
        tag = self.get_by_id(tag_id)
        if tag is None:
            return None
        for field, value in kwargs.items():
            if field in {"name", "slug"}:
                setattr(tag, field, value)
        self.session.flush()
        return tag

    # ── DELETE ────────────────────────────────────────────────────────
    def delete(self, tag_id: int) -> bool:
        """Удаляет тег (записи в post_tags удалятся каскадно)."""
        tag = self.get_by_id(tag_id)
        if tag is None:
            return False
        self.session.delete(tag)
        self.session.flush()
        return True

    # ── BONUS: get_or_create ──────────────────────────────────────────
    def get_or_create(self, name: str, slug: str | None = None) -> tuple[Tag, bool]:
        """
        Возвращает (tag, created).
        Если тег с таким именем уже есть — возвращает его.
        Если нет — создаёт новый.
        """
        tag = self.get_by_name(name)
        if tag:
            return tag, False
        # Если slug не передан — генерируем из имени
        computed_slug = slug or name.lower().replace(" ", "-")
        tag = self.create(name=name, slug=computed_slug)
        return tag, True
