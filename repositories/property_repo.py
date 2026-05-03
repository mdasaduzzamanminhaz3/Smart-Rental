
class PropertyRepository:
    def __init__(self):
        self.properties =[]

    def add(self,property_obj):
        self.properties.append(property_obj)

    def get_all(self):
        return self.properties