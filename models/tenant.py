from .user import User

class Tenant(User):
    def __init__(self, user_id, name, phone):
        super().__init__(user_id, name, phone)