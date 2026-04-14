# Blog Platform — SQLAlchemy ORM Homework

Система управления блогом реализована с использованием **SQLAlchemy ORM** и **SQLite**.  
Домен: платформа для публикации статей (посты, теги, комментарии, профили пользователей).

---

## Модели

| Модель | Таблица | Назначение |
|---|---|---|
| `User` | `users` | Пользователь (username, email — UNIQUE) |
| `Profile` | `profiles` | Профиль пользователя (bio, location, website) |
| `Post` | `posts` | Статья (title, content, is_published) |
| `Tag` | `tags` | Тег (name, slug — UNIQUE) |
| `Comment` | `comments` | Комментарий к посту |
| `post_tags` | `post_tags` | Junction-таблица для связи Post ↔ Tag |

---

## Связи между таблицами

| Тип | Сущности | Описание |
|---|---|---|
| **One-to-One (1:1)** | `User` → `Profile` | У каждого пользователя ровно один профиль. `user_id` — UNIQUE FK |
| **One-to-Many (1:N)** | `User` → `Post` | Один пользователь пишет много постов |
| **One-to-Many (1:N)** | `User` → `Comment` | Один пользователь пишет много комментариев |
| **One-to-Many (1:N)** | `Post` → `Comment` | Один пост содержит много комментариев |
| **Many-to-Many (N:N)** | `Post` ↔ `Tag` | Пост имеет много тегов, тег — у многих постов. Через junction-таблицу `post_tags` |

---

## Реализованные части задания

### Part 1 — Data Modeling
- `User ↔ Profile` — **One-to-One** через `uselist=False` и UNIQUE FK
- `User → Post, Comment` — **One-to-Many**
- `Post ↔ Tag` — **Many-to-Many** через явную junction-таблицу `post_tags`

### Part 2 — CRUD (для User)
- `create` — создание пользователя с профилем (1:1 автоматически)
- `get_by_id` — поиск по ID
- `update` — обновление полей User и Profile
- `delete` — удаление с каскадом (Profile, Post, Comment)

### Part 3 — Queries
- Поиск по ID: `get_by_id(post_id)`
- Поиск по полю: `get_by_username()`, `get_by_email()`
- Связанные данные: `get_by_author(user_id)` — все посты пользователя
- Фильтр через связь: `get_published_by_tag(tag_name)` — посты по тегу (JOIN через M:N)
- **Bonus JOIN**: `get_all_with_stats()` — JOIN Post + User + count(tags) + count(comments)

### Part 4 — Data
- 3+ пользователя с реалистичными данными
- 4 поста с разными тегами и статусами публикации
- 4 тега: Python, Databases, UX Design, ORM
- 4 комментария от разных пользователей к разным постам

### Part 5 — Demonstration
Запустить `main.py` — он создаёт БД, добавляет данные и выполняет все операции.

### Bonus
- ✅ `get_or_create` — в `UserRepository` и `TagRepository`
- ✅ Уникальные ограничения: `email`, `username` в `users`; `name`, `slug` в `tags`
- ✅ Валидация данных через `@validates` (email, username)
- ✅ Логирование SQL-запросов (`echo=True` в engine)
- ✅ Сложный запрос с `JOIN` + `GROUP BY` + `func.count()`

---

## Структура проекта

```
sqlalchemy/
├── database.py                    # Engine, Session, Base, init_db()
├── main.py                        # Демо всех частей (Part 5)
├── index.html                     # UI/UX — визуальный дашборд
├── requirements.txt
├── .gitignore
│
├── models/
│   ├── associations.py            # Junction-таблица post_tags (M:N)
│   ├── user.py                    # User + @validates + UNIQUE
│   ├── profile.py                 # Profile (1:1 → User)
│   ├── post.py                    # Post (N:1 User, N:N Tag, 1:N Comment)
│   ├── tag.py                     # Tag (N:N с Post)
│   └── comment.py                 # Comment (N:1 Post, N:1 User)
│
└── repositories/
    ├── user_repository.py         # CRUD + get_or_create
    ├── post_repository.py         # CRUD + queries + JOIN
    ├── tag_repository.py          # CRUD + get_or_create
    └── comment_repository.py      # CRUD
```

---

## Как запустить

### 1. Активировать виртуальное окружение
```bash
# Windows
env\Scripts\activate
```

### 2. Установить зависимости
```bash
pip install -r requirements.txt
```

### 3. Запустить демонстрацию
```bash
python main.py
```

> Каждый запуск удаляет `blog.db` и создаёт заново — чистая демонстрация.

### 4. Открыть UI-дашборд
Открыть `index.html` в браузере.

---

## Технологии

| | Версия |
|---|---|
| Python | 3.12 |
| SQLAlchemy | 2.0.49 |
| SQLite | встроен в Python |
