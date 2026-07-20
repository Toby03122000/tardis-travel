from lib.place_repository import PlaceRepository
from lib.place import Place
from datetime import date

def test_all_places(db_connection):
    db_connection.seed('seeds/database_schema.sql')
    db_connection.seed('seeds/test_users.sql')
    db_connection.seed('seeds/test_places.sql')
    repo = PlaceRepository(db_connection)
    result = repo.all()
    assert result == [
        Place(1900, 'test description', 200, date(1900, 1, 15), date(1900, 1, 16), 1, 1),
        Place(1800, 'test description 1', 100, date(1800, 3, 20), date(1800, 3, 21), 1, 2)
    ]

def test_create_place(db_connection):
    db_connection.seed('seeds/database_schema.sql')
    db_connection.seed('seeds/test_users.sql')
    db_connection.seed('seeds/test_places.sql')
    repo = PlaceRepository(db_connection)
    new_place = Place(1700, 'test description 2', 150, date(1700, 8, 20), date(1700, 8, 21), 1, 3)
    repo.create(new_place)
    result = repo.all()
    assert result == [
        Place(1900, 'test description', 200, date(1900, 1, 15), date(1900, 1, 16), 1, 1),
        Place(1800, 'test description 1', 100, date(1800, 3, 20), date(1800, 3, 21), 1, 2),
        Place(1700, 'test description 2', 150, date(1700, 8, 20), date(1700, 8, 21), 1, 3)
    ]

def test_find_by_place_id(db_connection):
    db_connection.seed('seeds/database_schema.sql')
    db_connection.seed('seeds/test_users.sql')
    db_connection.seed('seeds/test_places.sql')
    repo = PlaceRepository(db_connection)
    place_id = 1
    returned_place = repo.find_by_place_id(place_id)
    assert returned_place.era == 1900
