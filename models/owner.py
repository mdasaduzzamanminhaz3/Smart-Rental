from .user import User

class Owner(User):
    def __init__(self, user_id, name, phone):
        super().__init__(user_id, name, phone)
        self.properties=[]

    def add_property(self,property_obj):
        self.properties.append(property_obj)
    
    def get_properties(self):
        return self.properties
    