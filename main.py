"""
main.py — демонстрационный скрипт (Part 5).

Покрывает:
  Part 1 — создание таблиц и связей (1:1, 1:N, N:N)
  Part 2 — CRUD для User
  Part 3 — запросы: по ID, по полю, через связи, фильтр по тегу, JOIN
  Part 4 — заполнение реалистичными данными
  Bonus   — get_or_create, валидация, SQL-логирование, сложный JOIN

Запуск: python main.py
"""

import os

from database import init_db, SessionLocal
from repositories.user_repository import UserRepository
from repositories.post_repository import PostRepository
from repositories.tag_repository import TagRepository
from repositories.comment_repository import CommentRepository

DB_FILE = "blog.db"


def sep(title: str) -> None:
    print(f"\n{'=' * 55}")
    print(f"  {title}")
    print("=" * 55)


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────
def main() -> None:

    # Сбрасываем БД при каждом запуске (чистая демонстрация)
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        print(f"[INFO] Removed old '{DB_FILE}'")

    # Part 1 — создаём таблицы
    init_db()

    session = SessionLocal()

    try:
        user_repo    = UserRepository(session)
        post_repo    = PostRepository(session)
        tag_repo     = TagRepository(session)
        comment_repo = CommentRepository(session)

        # ═══════════════════════════════════════════════════════
        # PART 4 — Заполнение БД реалистичными данными
        # ═══════════════════════════════════════════════════════
        sep("PART 4 | Создаём пользователей (с профилями 1:1)")

        alice, _ = user_repo.get_or_create(
            username="alice_writes",
            email="alice@blog.com",
            password_hash="$2b$12$alice_hash",
        )
        alice = user_repo.update(
            alice.id,
            bio="Tech blogger & Python enthusiast",
            location="Almaty, Kazakhstan",
            website="https://alice.dev",
        )

        bob, _ = user_repo.get_or_create(
            username="bob_codes",
            email="bob@blog.com",
            password_hash="$2b$12$bob_hash",
        )
        bob = user_repo.update(bob.id, bio="Backend developer, loves databases", location="Astana")

        carol, created = user_repo.get_or_create(
            username="carol_ux",
            email="carol@blog.com",
            password_hash="$2b$12$carol_hash",
        )
        carol = user_repo.update(carol.id, bio="UX designer & occasional blogger", location="Berlin")

        for u in user_repo.get_all():
            print(f"  {u}  |  profile location: {u.profile.location}")

        # ── Теги (N:N будут привязаны к постам) ──
        sep("PART 4 | Создаём теги (get_or_create Bonus)")

        python_tag, c1 = tag_repo.get_or_create("Python",   "python")
        db_tag,     c2 = tag_repo.get_or_create("Databases", "databases")
        ux_tag,     c3 = tag_repo.get_or_create("UX Design", "ux-design")
        orm_tag,    c4 = tag_repo.get_or_create("ORM",       "orm")

        print(f"  python_tag   created={c1}: {python_tag}")
        print(f"  db_tag       created={c2}: {db_tag}")
        print(f"  ux_tag       created={c3}: {ux_tag}")
        print(f"  orm_tag      created={c4}: {orm_tag}")

        # Повторный вызов — НЕ создаёт дубликат
        same_tag, c5 = tag_repo.get_or_create("Python", "python")
        print(f"  get_or_create 'Python' again — created={c5}: {same_tag}")

        # ── Посты (1:N User→Post + N:N Post↔Tag) ──
        sep("PART 4 | Создаём посты (1:N + N:N с тегами)")

        post1 = post_repo.create(
            user_id=alice.id,
            title="Getting Started with SQLAlchemy ORM",
            content="SQLAlchemy is the most popular Python ORM. In this post we explore "
                    "the basics of models, sessions, and relationships.",
            is_published=True,
            tags=[python_tag, db_tag, orm_tag],
        )
        post2 = post_repo.create(
            user_id=alice.id,
            title="Understanding Database Relationships",
            content="One-to-One, One-to-Many, Many-to-Many — let's break them down "
                    "with real examples using SQLAlchemy 2.0.",
            is_published=True,
            tags=[db_tag, orm_tag],
        )
        post3 = post_repo.create(
            user_id=bob.id,
            title="Why I Switched from Raw SQL to ORM",
            content="After years of writing raw SQL, I finally gave ORM a chance. "
                    "Here's what I learned.",
            is_published=True,
            tags=[python_tag, db_tag],
        )
        post4 = post_repo.create(
            user_id=carol.id,
            title="Designing User-Friendly Data Forms",
            content="UX principles applied to database-driven forms.",
            is_published=False,  # черновик
            tags=[ux_tag],
        )

        for p in [post1, post2, post3, post4]:
            tag_names = [t.name for t in p.tags]
            print(f"  {p} | tags: {tag_names}")

        # ── Комментарии (1:N Post→Comment + 1:N User→Comment) ──
        sep("PART 4 | Создаём комментарии (1:N)")

        c1 = comment_repo.create(post1.id, bob.id,   "Great intro! Very clear explanation.")
        c2 = comment_repo.create(post1.id, carol.id, "SQLAlchemy 2.0 syntax is much cleaner.")
        c3 = comment_repo.create(post2.id, bob.id,   "I finally understood M:N, thanks!")
        c4 = comment_repo.create(post3.id, alice.id, "Totally agree. ORM saves so much time.")

        print(f"  {c1}")
        print(f"  {c2}")
        print(f"  {c3}")
        print(f"  {c4}")

        # ═══════════════════════════════════════════════════════
        # PART 2 — CRUD для User
        # ═══════════════════════════════════════════════════════
        sep("PART 2 | CRUD — Create")
        new_user, _ = user_repo.get_or_create(
            username="dave_test",
            email="dave@blog.com",
            password_hash="$2b$12$dave_hash",
        )
        new_user = user_repo.update(new_user.id, bio="Temporary test user", location="London")
        print(f"  Created: {new_user} | bio: {new_user.profile.bio}")

        sep("PART 2 | CRUD — Read (get_by_id)")
        found = user_repo.get_by_id(new_user.id)
        print(f"  Found by id={new_user.id}: {found}")

        sep("PART 2 | CRUD — Update")
        updated = user_repo.update(new_user.id, bio="Updated bio for dave", location="Paris")
        print(f"  Updated: {updated} | new location: {updated.profile.location}")

        sep("PART 2 | CRUD — Delete")
        deleted = user_repo.delete(new_user.id)
        print(f"  Deleted user id={new_user.id}: {deleted}")
        print(f"  Verify — get_by_id: {user_repo.get_by_id(new_user.id)}")

        # ═══════════════════════════════════════════════════════
        # PART 3 — Queries
        # ═══════════════════════════════════════════════════════

        # 3a. Поиск по ID
        sep("PART 3 | Query — поиск по ID")
        p = post_repo.get_by_id(post1.id)
        print(f"  get_by_id({post1.id}): {p}")

        # 3b. Поиск по другому полю
        sep("PART 3 | Query — поиск по username")
        u = user_repo.get_by_username("alice_writes")
        print(f"  get_by_username('alice_writes'): {u}")
        u2 = user_repo.get_by_email("bob@blog.com")
        print(f"  get_by_email('bob@blog.com'): {u2}")

        # 3c. Получить связанные данные (все посты пользователя)
        sep("PART 3 | Query — все посты Alice (через связь)")
        alice_posts = post_repo.get_by_author(alice.id)
        for ap in alice_posts:
            print(f"  {ap} | author: {ap.author.username}")

        # 3d. Фильтрация через связь (посты с тегом)
        sep("PART 3 | Query — посты с тегом 'Databases' через M:N")
        db_posts = post_repo.get_published_by_tag("Databases")
        for dp in db_posts:
            tag_names = [t.name for t in dp.tags]
            print(f"  {dp} | tags: {tag_names}")

        # 3e. Bonus: сложный JOIN запрос
        sep("PART 3 | BONUS — сложный JOIN (post + author + tag_count + comment_count)")
        stats = post_repo.get_all_with_stats()
        print(f"  {'Title':<45} {'Author':<15} {'Tags':>5} {'Comments':>9}")
        print(f"  {'-'*80}")
        for post, author_name, tag_count, comment_count in stats:
            title = post.title[:43] + ".." if len(post.title) > 43 else post.title
            print(f"  {title:<45} {author_name:<15} {tag_count:>5} {comment_count:>9}")

        # 3f. Профиль пользователя (1:1)
        sep("PART 3 | Query — профиль пользователя (1:1)")
        for u in user_repo.get_all():
            print(f"  {u} | location: {u.profile.location} | bio: {u.profile.bio}")

        # 3g. Комментарии к посту (1:N)
        sep("PART 3 | Query — комментарии к post1 (1:N)")
        for comment in comment_repo.get_by_post(post1.id):
            print(f"  [{comment.author.username}]: {comment.content}")

        # ═══════════════════════════════════════════════════════
        # BONUS — get_or_create демонстрация
        # ═══════════════════════════════════════════════════════
        sep("BONUS | get_or_create — идемпотентное создание")
        u_exist, was_created = user_repo.get_or_create(
            username="alice_writes", email="alice@blog.com"
        )
        print(f"  get_or_create alice (already exists) — created={was_created}: {u_exist}")

        u_new, was_created2 = user_repo.get_or_create(
            username="newbie_99",
            email="newbie@blog.com",
            password_hash="$2b$12$newbie_hash",
        )
        print(f"  get_or_create newbie (new user)      — created={was_created2}: {u_new}")

        session.commit()
        print("\n\n[OK] All parts completed successfully!\n")

    except Exception as exc:
        session.rollback()
        print(f"\n[ERROR] {exc}")
        raise
    finally:
        session.close()


if __name__ == "__main__":
    main()
