from lib.user import User
from lib.user_repository import UserRepository



def test_get_all_users(db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")

    repository = UserRepository(db_connection)

    users = repository.all()
    assert users == [User(1, "Test User")]

def test_creates_a_user(db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")

    repository = UserRepository(db_connection)

    repository.create(User("Second User"))
    assert repository.all() == [User(1, "Test User"), User(2, "Second User")]