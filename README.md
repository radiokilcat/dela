# Dela — Личный менеджер задач

Веб-сервис для учёта личных задач с поддержкой нескольких пользователей. Каждый пользователь видит только свои проекты и задачи.

## Стек

- **Backend:** Django 6, SQLite
- **Frontend:** Django-шаблоны, Bootstrap 5, Bootstrap Icons
- **Архитектура:** Class-Based Views, три приложения (accounts, projects, tasks)

## Функционал (MVP)

- Регистрация и вход
- Проекты с цветовой меткой (CRUD)
- Задачи внутри проектов (CRUD) — статус, приоритет, срок, исполнитель
- Список задач с фильтрацией по статусу и приоритету
- Дашборд: задачи на сегодня, просроченные, по проектам

## Быстрый старт

```bash
# Клонировать и перейти в папку
git clone <repo>
cd dela

# Установить зависимости
pip install -r requirements.txt

# Применить миграции
python manage.py migrate

# Создать суперпользователя (опционально)
python manage.py createsuperuser

# Запустить сервер
python manage.py runserver
```

Открыть в браузере: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Структура проекта

```
dela/
├── config/          # настройки Django, маршруты
├── accounts/        # регистрация, логин, логаут
├── projects/        # проекты
├── tasks/           # задачи, дашборд
├── templates/       # HTML-шаблоны
├── static/          # статические файлы
├── manage.py
└── requirements.txt
```

## Модели

### Project
| Поле | Тип | Описание |
|------|-----|----------|
| name | CharField | Название |
| description | TextField | Описание |
| owner | FK → User | Владелец |
| color | CharField | HEX-цвет метки |

### Task
| Поле | Тип | Описание |
|------|-----|----------|
| title | CharField | Название |
| project | FK → Project | Проект |
| status | CharField | todo / in_progress / review / done |
| priority | CharField | low / medium / high / critical |
| due_date | DateField | Срок выполнения |
| creator | FK → User | Создатель |
| assignee | FK → User | Исполнитель |
