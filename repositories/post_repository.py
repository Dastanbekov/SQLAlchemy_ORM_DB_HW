"""
repositories/post_repository.py — CRUD + запросы через связи для модели Post.

Part 3 — Queries:
  - get_by_id             — поиск по ID
  - get_by_author         — получить все посты пользователя (через связь)
  - get_published_by_tag  — найти опубликованные посты с заданным тегом (фильтр через M:N)
  - get_with_join         — сложный запрос с JOIN (Bonus)
"""

from sqlalchemy.orm import Session
from sqlalchemy import func

from models.post import Post
from models.tag import Tag
from models.associations import post_tags
from models.user import User


class PostRepository:
    """Репозиторий для работы с постами."""

    def __init__(self, session: Session) -> None:
        self.session = session

    # ── CREATE ────────────────────────────────────────────────────────
    def create(
        self,
        user_id: int,
        title: str,
        content: str,
        is_published: bool = False,
        tags: list["Tag"] | None = None,  # noqa: F821
    ) -> Post:
        """Создаёт пост. Можно сразу прикрепить теги."""
        post = Post(
            user_id=user_id,
            title=title,
            content=content,
            is_published=is_published,
        )
        if tags:
            post.tags = tags
        self.session.add(post)
        self.session.flush()
        return post

    # ── READ ──────────────────────────────────────────────────────────
    def get_by_id(self, post_id: int) -> Post | None:
        """Поиск по ID."""
        return self.session.get(Post, post_id)

    def get_all_published(self) -> list[Post]:
        """Только опубликованные посты."""
        return self.session.query(Post).filter(Post.is_published == True).all()  # noqa: E712

    def get_by_author(self, user_id: int) -> list[Post]:
        """
        Получить все посты конкретного пользователя.
        Part 3: получить связанные данные через relationship.
        """
        return (
            self.session.query(Post)
            .filter(Post.user_id == user_id)
            .order_by(Post.created_at.desc())
            .all()
        )

    def get_published_by_tag(self, tag_name: str) -> list[Post]:
        """
        Найти все опубликованные посты с заданным тегом.
        Part 3: фильтрация через связь M:N.
        """
        return (
            self.session.query(Post)
            .join(post_tags, Post.id == post_tags.c.post_id)
            .join(Tag, Tag.id == post_tags.c.tag_id)
            .filter(Tag.name == tag_name, Post.is_published == True)  # noqa: E712
            .all()
        )

    def get_all_with_stats(self) -> list[tuple]:
        """
        Bonus: сложный запрос с JOIN.
        Возвращает (post, author_username, tag_count, comment_count).
        """
        from models.comment import Comment

        result = (
            self.session.query(
                Post,
                User.username,
                func.count(post_tags.c.tag_id.distinct()).label("tag_count"),
                func.count(Comment.id.distinct()).label("comment_count"),
            )
            .join(User, Post.user_id == User.id)
            .outerjoin(post_tags, Post.id == post_tags.c.post_id)
            .outerjoin(Comment, Post.id == Comment.post_id)
            .group_by(Post.id, User.username)
            .all()
        )
        return result

    # ── UPDATE ────────────────────────────────────────────────────────
    def update(self, post_id: int, **kwargs) -> Post | None:
        """Обновляет поля поста."""
        post = self.get_by_id(post_id)
        if post is None:
            return None

        allowed = {"title", "content", "is_published"}
        for field, value in kwargs.items():
            if field in allowed:
                setattr(post, field, value)

        self.session.flush()
        return post

    def add_tag(self, post_id: int, tag: "Tag") -> Post | None:  # noqa: F821
        """Добавить тег к посту (M:N)."""
        post = self.get_by_id(post_id)
        if post is None:
            return None
        if tag not in post.tags:
            post.tags.append(tag)
            self.session.flush()
        return post

    def remove_tag(self, post_id: int, tag: "Tag") -> Post | None:  # noqa: F821
        """Убрать тег из поста (M:N)."""
        post = self.get_by_id(post_id)
        if post and tag in post.tags:
            post.tags.remove(tag)
            self.session.flush()
        return post

    # ── DELETE ────────────────────────────────────────────────────────
    def delete(self, post_id: int) -> bool:
        """Удаляет пост (каскадно удаляет комментарии и записи в post_tags)."""
        post = self.get_by_id(post_id)
        if post is None:
            return False
        self.session.delete(post)
        self.session.flush()
        return True
