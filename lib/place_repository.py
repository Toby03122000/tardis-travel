from lib.place import Place

class PlaceRepository():
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        all_places = self._connection.execute('SELECT * FROM places')
        return [
            Place(place['era'], place['place_description'],
                place['price'], place['available_from'], place['available_to'],
                place['place_owner'], place['place_id']) for place in all_places
        ]

    def create(self, place):
        self._connection.execute('INSERT INTO places (era, place_description, price, available_from, available_to, place_owner) ' \
        'VALUES (%s, %s, %s, %s, %s, %s)', [place.era, place.place_description, place.price, 
                                            place.available_from, place.available_to, place.place_owner])
        return None
    
    def find_by_place_id(self, place_id):
        place_details = self._connection.execute(
            'SELECT * FROM places WHERE place_id = %s', [place_id]
        )[0]
        if not place_details:
            return None
        return Place(
            place_details['era'],
            place_details['place_description'],
            place_details['price'], 
            place_details['available_from'], 
            place_details['available_to'],
            place_details['place_owner'],
            place_details['place_id']
        )