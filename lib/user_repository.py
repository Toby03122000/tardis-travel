from lib.user import User

class UserRepository:
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute('SELECT * FROM users')
        users = []

        for row in rows:
            item = User(row["user_id"], row["username"])
            users.append(item)
        return users
    
    def create(self, user):
        self._connection.execute(
            'INSERT INTO users(username) VALUES (%s)',
            [user.username]            
        )
        return None