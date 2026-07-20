from lib.user import User

def test_user_init_method_creates_user():
    test_user = User('test_user', 1)
    assert test_user.user_id == 1
    assert test_user.username == 'test_user'

def test_user_init_method_for_empty_string():
    test_user = User('', 1)
    assert test_user.user_id == 1
    assert test_user.username == ''

def test_user_init_method_for_default_user_id():
    test_user = User('test_user')
    assert test_user.user_id == None
    assert test_user.username == 'test_user'

def test_user_eq_method_for_2_equal_users():
    test_user_1 = User('test_user', 1)
    test_user_2 = User('test_user', 1)
    assert test_user_1 == test_user_2

def test_user_eq_method_for_2_unequal_usernames():
    test_user_1 = User('test_user', 1)
    test_user_2 = User('test_username', 1)
    assert test_user_1 != test_user_2

def test_user_eq_method_for_2_unequal_user_ids():
    test_user_1 = User('test_user', 1)
    test_user_2 = User('test_user', 2)
    assert test_user_1 != test_user_2

def test_user_repr_method():
    test_user = User('test_user', 1)
    assert str(test_user) == 'User(1, test_user)'