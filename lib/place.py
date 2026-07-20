class Place():
    
    def __init__(self, era, place_description, price, available_from, available_to, place_owner, place_id= None):
        self.place_id = place_id
        self.era = era
        self.place_description = place_description
        self.price = price
        self.available_from = available_from
        self.available_to = available_to
        self.place_owner = place_owner

    def __repr__(self):
        return f'Place({self.place_id}, {self.era}, {self.place_description}, {self.price}, {self.available_from}, {self.available_to}, {self.place_owner})'
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__