from repositories.property_repo import PropertyRepository

class PropertyService:
    def __init__(self):
        self.repo = PropertyRepository()

    def add_property(self,property_obj):
        self.repo.add(property_obj)
    def list_properties(self):
        return self.repo.get_all()