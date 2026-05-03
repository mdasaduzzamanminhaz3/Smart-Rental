
class Property:
    def __init__(self,property_id,title,location,rent):
        self.id = property_id
        self.title=title
        self.location=location
        self.rent=rent
        self.is_available=True
        
    def __str__(self):
        return f"Title: {self.title},Location: {self.location},Rent{self.rent}"