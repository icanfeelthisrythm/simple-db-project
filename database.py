import sqlite3

# Функция создаёт файл базы и таблицу, если их ещё нет
def init_db(db_name="app.db"):
    conn = sqlite3.connect(db_name)          # открываем (или создаём) файл
    cursor = conn.cursor()                   # "ручка", которой пишем в базу
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)
    conn.commit()                            # сохраняем изменения
    conn.close()

# Добавляет нового пользователя
def add_user(name, email, db_name="app.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    conn.close()

# Возвращает всех пользователей списком
def get_all_users(db_name="app.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM users")
    users = cursor.fetchall()                # забираем все найденные строки
    conn.close()
    return users