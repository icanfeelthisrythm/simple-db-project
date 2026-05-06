# Simple Database Project

Простой проект для демонстрации работы с SQLite базой данных на Python.

## 📋 Описание

Проект включает:
- Работу с SQLite базой данных
- CRUD операции (создание, чтение, удаление)
- Автоматические тесты на pytest
- Примеры использования

## 🚀 Установка

1. Клонируйте репозиторий:
```
git clone https://github.com/icanfeelthisrythm/simple-db-project.git
cd simple-db-project
```

2. Установите зависимости:
```pip install -r requirements.txt```

📖 Использование
Инициализация базы данных:

```
from database import init_db
init_db()
```

Добавление пользователя:

```
from database import add_user
add_user("Иван", "ivan@mail.com")
```

Получение всех пользователей:

```
from database import get_all_users
users = get_all_users()
print(users)
```

🧪 Тесты
Запуск тестов:

```
pytest -v
```

📁 Структура проекта

```
simple-db-project/
├── database.py          # Основные функции работы с БД
├── test_database.py     # Автоматические тесты
├── run.py              # Пример использования
├── requirements.txt    # Зависимости
└── README.md          # Документация
```

👤 Автор
@icanfeelthisrythm
