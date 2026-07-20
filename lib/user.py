class User:
    def __init__(self, username, user_id = None):
        self.user_id = user_id
        self.username = username

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
    def __repr__(self):
        return f"User({self.user_id}, {self.username})"