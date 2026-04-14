"""
repositories/comment_repository.py — CRUD для модели Comment.
"""

from sqlalchemy.orm import Session

from models.comment import Comment


class CommentRepository:
    """Репозиторий для работы с комментариями."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, post_id: int, user_id: int, content: str) -> Comment:
        """Создаёт новый комментарий."""
        comment = Comment(post_id=post_id, user_id=user_id, content=content)
        self.session.add(comment)
        self.session.flush()
        return comment

    def get_by_id(self, comment_id: int) -> Comment | None:
        """Поиск по ID."""
        return self.session.get(Comment, comment_id)

    def get_by_post(self, post_id: int) -> list[Comment]:
        """Все комментарии к конкретному посту."""
        return (
            self.session.query(Comment)
            .filter(Comment.post_id == post_id)
            .order_by(Comment.created_at)
            .all()
        )

    def get_by_user(self, user_id: int) -> list[Comment]:
        """Все комментарии конкретного пользователя."""
        return self.session.query(Comment).filter(Comment.user_id == user_id).all()

    def update(self, comment_id: int, content: str) -> Comment | None:
        """Обновляет текст комментария."""
        comment = self.get_by_id(comment_id)
        if comment is None:
            return None
        comment.content = content
        self.session.flush()
        return comment

    def delete(self, comment_id: int) -> bool:
        """Удаляет комментарий по ID."""
        comment = self.get_by_id(comment_id)
        if comment is None:
            return False
        self.session.delete(comment)
        self.session.flush()
        return True
