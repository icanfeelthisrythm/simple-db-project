from database import init_db, add_user, get_all_users

# 1. Создаём базу
init_db()

# 2. Добавляем двух людей
add_user("Алексей", "alex@mail.ru")
add_user("Мария", "maria@mail.ru")

# 3. Показываем, что получилось
print("Все пользователи:")
for user in get_all_users():
    print(user)