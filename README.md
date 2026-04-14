# 📚 Library ORM System

Учебный проект по домашней работе **SQLAlchemy ORM (SQLite)**.  
Реализована система управления библиотекой — авторы, книги, читатели, аренда.

---

## 🎯 Что это

Система позволяет:
- Добавлять и управлять **авторами** и **книгами**
- Регистрировать **читателей**
- **Выдавать** книги читателям и фиксировать **возврат**
- Хранить полную **историю аренды**

---

## 🗂 Структура проекта

```
sqlalchemy/
├── database.py                    # Подключение к БД, сессия, Base
├── main.py                        # Запуск демонстрации всех операций
├── index.html                     # UI/UX — визуальный дашборд системы
├── requirements.txt               # Зависимости проекта
├── .gitignore
│
├── models/                        # ORM-модели (таблицы)
│   ├── author.py                  # Автор
│   ├── book.py                    # Книга
│   ├── user.py                    # Читатель
│   └── borrow_record.py           # Запись об аренде
│
└── repositories/                  # CRUD-операции
    ├── author_repository.py
    ├── book_repository.py
    ├── user_repository.py
    └── borrow_repository.py
```

---

## 🗄 Схема базы данных

```
authors          books              borrow_records       users
─────────        ──────────────     ──────────────────   ──────────
id (PK)    1──N  id (PK)      1──N  id (PK)         N──1 id (PK)
name             title              user_id (FK)         name
bio              year               book_id (FK)         email
born_year        isbn (UNIQUE)      borrowed_at          phone
created_at       is_available       returned_at          created_at
                 author_id (FK)     is_returned
```

**Связи:**
| Связь | Тип | Описание |
|---|---|---|
| `Author → Book` | One-to-Many | Один автор пишет много книг |
| `User → BorrowRecord` | One-to-Many | Один читатель берёт много книг |
| `Book → BorrowRecord` | One-to-Many | Книга выдаётся много раз (последовательно) |

---

## ⚙️ Установка и запуск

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

> Каждый запуск создаёт БД с нуля (`library.db` удаляется и пересоздаётся).

### 4. Открыть UI-дашборд

Открыть файл `index.html` в браузере — визуализация схемы, данных и архитектуры.

---

## 🧩 Что реализовано

### Модели (`models/`)

| Файл | Модель | Поля |
|---|---|---|
| `author.py` | `Author` | id, name, bio, born_year, created_at |
| `book.py` | `Book` | id, title, year, isbn, is_available, author_id |
| `user.py` | `User` | id, name, email, phone, created_at |
| `borrow_record.py` | `BorrowRecord` | id, user_id, book_id, borrowed_at, returned_at, is_returned |

### Репозитории (`repositories/`)

Каждый репозиторий содержит полный набор CRUD-операций:

| Метод | Описание |
|---|---|
| `create(...)` | Создать запись |
| `get_by_id(id)` | Получить по ID |
| `get_all()` | Получить все записи |
| `update(id, **kwargs)` | Обновить поля |
| `delete(id)` | Удалить по ID |

**Дополнительные методы:**
- `BookRepository.get_available()` — книги доступные для выдачи
- `BookRepository.get_by_author(author_id)` — книги конкретного автора
- `UserRepository.get_by_email(email)` — поиск читателя по email
- `BorrowRepository.borrow_book(user_id, book_id)` — выдать книгу
- `BorrowRepository.return_book(record_id)` — вернуть книгу
- `BorrowRepository.get_active_borrows()` — все активные аренды
- `BorrowRepository.get_user_history(user_id)` — история читателя

---

## 🛠 Технологии

| Технология | Версия | Роль |
|---|---|---|
| Python | 3.12 | Язык |
| SQLAlchemy | 2.0.49 | ORM |
| SQLite | встроен | База данных |
| greenlet | 3.4.0 | Зависимость SQLAlchemy |

---

## 📋 Пример вывода

```
[OK] Database tables created successfully!

==================================================
  Создаём авторов
==================================================
Автор создан: <Author id=1 name='Лев Толстой'>
Автор создан: <Author id=2 name='Фёдор Достоевский'>

==================================================
  Выдаём книги
==================================================
Запись об аренде: <BorrowRecord id=1 user_id=1 book_id=1 returned=False>
Попытка взять занятую книгу: None

==================================================
  Возвращаем книгу
==================================================
Возврат: <BorrowRecord id=1 user_id=1 book_id=1 returned=True>

[OK] Vse operacii vypolneny uspeshno!
```

---

## 📁 Git история

```
99e1ba0  fixed unique error by deleting db before each run omg it took me a while
c357aac  updated requirements added all the packages with versions
718a4fc  main.py to test everything i hope it runs without errors
05c6c4c  added repositories for crud operations hopefully works
8d410cc  added models folder with author book user and borrow stuff
386856b  created database.py for connecting to sqlite idk if engine is correct
a5e2a15  added gitignore and requirements ok i think this is right
```
