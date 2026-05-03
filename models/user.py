class User:
    def __init__(self,user_id,name,phone):
        self._id = user_id
        self._name= name
        self._phone=phone

    def get_id(self):
        return self._id
    def get_name(self):
        return self._name
    def get_phone_number(self):
        return self._phone
    