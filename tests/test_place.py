from lib.place import Place

def test_place_contructs():
    test_place = Place(1900, 'test description', 200, '1900-01-15', '1900-01-16', 1, 1)
    assert test_place.place_id == 1
    assert test_place.era == 1900
    assert test_place.place_description == 'test description'
    assert test_place.price == 200
    assert test_place.available_from == '1900-01-15'
    assert test_place.available_to == '1900-01-16'
    assert test_place.place_owner == 1

def test_string_representation():
    test_place = Place(1900, 'test description', 200, '1900-01-15', '1900-01-16', 1, 1)
    assert str(test_place) == 'Place(1, 1900, test description, 200, 1900-01-15, 1900-01-16, 1)'

def test_two_identical_instances_comparable():
    test_place = Place(1, 1900, 'test description', 200, '1900-01-15', '1900-01-16', 1)
    test_place_1 = Place(1, 1900, 'test description', 200, '1900-01-15', '1900-01-16', 1)
    assert test_place == test_place_1