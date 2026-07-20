from lib.booking import Booking
from datetime import date

def test_booking_constructs():
    booking = Booking(1, 1, date(2026, 5, 19), False, 1)
    assert booking.booking_id == 1
    assert booking.place_in_time == 1
    assert booking.booker == 1
    assert booking.booked == False
    assert booking.booking_date == date(2026, 5, 19)

def test_booking_formats_nicely():
    booking = Booking(1, 1, date(2026, 5, 19), False, 1)
    assert str(booking) == "Booking(1, 1, 1, False, 2026-05-19)"

def test_two_bookings_are_equal():
    booking1 = Booking(1, 1, date(2026, 5, 19), False, 1)
    booking2 = Booking(1, 1, date(2026, 5, 19), False, 1)
    assert booking1 == booking2