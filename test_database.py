import pytest
from database import init_db, add_user, get_all_users

# @pytest.fixture говорит: "перед каждым тестом сделай это"
@pytest.fixture
def temp_db(tmp_path):
    # tmp_path — временная папка, pytest создаёт её автоматически для каждого теста
    db_file = tmp_path / "test.db"
    init_db(db_file)
    return db_file

def test_add_and_read(temp_db):
    add_user("Тест", "test@mail.com", temp_db)
    users = get_all_users(temp_db)
    assert len(users) == 1          # проверяем, что пользователь ровно 1
    assert users[0][1] == "Тест"    # проверяем, что имя совпадает

def test_unique_email(temp_db):
    add_user("Анна", "anna@mail.com", temp_db)
    # Если добавим ту же почту снова, база должна выдать ошибку
    with pytest.raises(Exception):
        add_user("Пётр", "anna@mail.com", temp_db)