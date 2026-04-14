"""
main.py — точка входа. Демонстрирует работу системы управления библиотекой.

Запустить: python main.py
"""

import os

from database import init_db, SessionLocal
from repositories.author_repository import AuthorRepository
from repositories.book_repository import BookRepository
from repositories.user_repository import UserRepository
from repositories.borrow_repository import BorrowRepository

DB_FILE = "library.db"


def print_separator(title: str) -> None:
    print(f"\n{'=' * 50}")
    print(f"  {title}")
    print("=" * 50)


def main() -> None:
    # Шаг 1: сбрасываем БД чтобы каждый запуск был чистым
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        print(f"[INFO] Old database '{DB_FILE}' removed.")

    # Шаг 2: создаём таблицы заново
    init_db()

    session = SessionLocal()

    try:
        author_repo = AuthorRepository(session)
        book_repo = BookRepository(session)
        user_repo = UserRepository(session)
        borrow_repo = BorrowRepository(session)

        # ── Авторы ─────────────────────────────────────────
        print_separator("Создаём авторов")

        leo = author_repo.create(
            name="Лев Толстой",
            bio="Великий русский писатель",
            born_year=1828,
        )
        fyodor = author_repo.create(
            name="Фёдор Достоевский",
            bio="Автор психологических романов",
            born_year=1821,
        )
        print(f"Автор создан: {leo}")
        print(f"Автор создан: {fyodor}")

        # ── Книги ──────────────────────────────────────────
        print_separator("Создаём книги")

        war_and_peace = book_repo.create(
            title="Война и мир",
            author_id=leo.id,
            year=1869,
            isbn="978-5-699-20755-0",
        )
        anna_karenina = book_repo.create(
            title="Анна Каренина",
            author_id=leo.id,
            year=1877,
        )
        crime = book_repo.create(
            title="Преступление и наказание",
            author_id=fyodor.id,
            year=1866,
            isbn="978-5-04-103829-9",
        )
        print(f"Книга создана: {war_and_peace}")
        print(f"Книга создана: {anna_karenina}")
        print(f"Книга создана: {crime}")

        # ── Пользователи ───────────────────────────────────
        print_separator("Создаём пользователей")

        alice = user_repo.create(
            name="Алиса Иванова",
            email="alice@example.com",
            phone="+7-999-111-22-33",
        )
        bob = user_repo.create(
            name="Боб Петров",
            email="bob@example.com",
        )
        print(f"Пользователь создан: {alice}")
        print(f"Пользователь создан: {bob}")

        # ── Выдача книг ────────────────────────────────────
        print_separator("Выдаём книги")

        record1 = borrow_repo.borrow_book(user_id=alice.id, book_id=war_and_peace.id)
        record2 = borrow_repo.borrow_book(user_id=bob.id, book_id=crime.id)
        print(f"Запись об аренде: {record1}")
        print(f"Запись об аренде: {record2}")

        # Попытка взять уже выданную книгу
        failed = borrow_repo.borrow_book(user_id=bob.id, book_id=war_and_peace.id)
        print(f"Попытка взять занятую книгу: {failed}")  # должно быть None

        # ── Доступные книги ────────────────────────────────
        print_separator("Доступные книги")
        for book in book_repo.get_available():
            print(f"  доступна: {book}")

        # ── Возврат книги ──────────────────────────────────
        print_separator("Возвращаем книгу")

        returned = borrow_repo.return_book(record_id=record1.id)
        print(f"Возврат: {returned}")

        # ── Активные аренды ────────────────────────────────
        print_separator("Активные аренды (невозвращённые)")
        for record in borrow_repo.get_active_borrows():
            print(f"  активна: {record}")

        # ── История пользователя ───────────────────────────
        print_separator(f"История аренды для: {alice.name}")
        for record in borrow_repo.get_user_history(alice.id):
            print(f"  {record}")

        # ── Обновление автора ──────────────────────────────
        print_separator("Обновляем данные автора")
        updated_leo = author_repo.update(leo.id, bio="Классик русской литературы XIX века")
        print(f"Обновлён: {updated_leo} | bio: {updated_leo.bio}")

        # ── Получить все книги автора ──────────────────────
        print_separator(f"Книги автора: {leo.name}")
        for book in book_repo.get_by_author(leo.id):
            print(f"  {book}")

        # ── Удаление ──────────────────────────────────────
        print_separator("Удаляем книгу 'Анна Каренина'")
        deleted = book_repo.delete(anna_karenina.id)
        print(f"Удалена: {deleted}")

        print_separator("Все книги после удаления")
        for book in book_repo.get_all():
            print(f"  {book}")

        session.commit()
        print("\n[OK] Vse operacii vypolneny uspeshno!\n")

    except Exception as exc:
        session.rollback()
        print(f"\n[ERROR] Oshibka: {exc}")
        raise
    finally:
        session.close()


if __name__ == "__main__":
    main()
