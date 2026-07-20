from lib.booking import Booking
from lib.booking_repository import BookingRepository
from datetime import date

def test_get_all_bookings(db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    repository = BookingRepository(db_connection)
    bookings = repository.all()
    assert bookings == [
        Booking(1, 1, date(1900, 1, 16), False, 1),
        Booking(1, 1, date(1900, 1, 15), True, 2)
    ]

def test_create_booking(db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    repository = BookingRepository(db_connection)
    repository.create(Booking(1, 1, date(1800, 3, 20)))
    bookings = repository.all()
    assert bookings == [
        Booking(1, 1, date(1900, 1, 16), False, 1),
        Booking(1, 1, date(1900, 1, 15), True, 2),
        Booking(1, 1, date(1800, 3, 20), False, 3)
    ]

def test_that_booking_is_confirmed(db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    repository = BookingRepository(db_connection)
    repository.mark_as_booked(1)
    bookings = repository.all()
    assert bookings == [
        Booking(1, 1, date(1900, 1, 15), True, 2),
        Booking(1, 1, date(1900, 1, 16), True, 1)
    ]

"""
test that get_all_outstanding_bookings returns all outstanding bookings with the 
booking_id, place_in_time(as era), booking_date and place_owner(as username)
"""
def test_get_all_outstanding_bookings(db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    repository = BookingRepository(db_connection)
    all_outstanding_bookings = repository.get_all_outstanding_bookings()
    assert all_outstanding_bookings == [
        {'username': 'Test User',
        'era': 1900,
        'booking_date': date(1900, 1, 16),
        'booking_id': 1}
    ]

