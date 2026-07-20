from lib.booking import Booking

class BookingRepository:

    def __init__(self, connection):
        self._connection = connection

    def all(self):
        all_bookings = self._connection.execute('SELECT * FROM bookings')
        return [
            Booking(booking["place_in_time"], booking["booker"], booking["booking_date"], booking["booked"], booking["booking_id"])
            for booking in all_bookings
        ]
    
    def create(self, booking):
        self._connection.execute(
            'INSERT INTO bookings (place_in_time, booker, booking_date, booked)' \
            'VALUES(%s, %s, %s, %s)',
            [booking.place_in_time, booking.booker, booking.booking_date, booking.booked]
        )
        return None
    
    def mark_as_booked(self, booking_id):
        self._connection.execute(
            'UPDATE bookings SET booked = True WHERE booking_id = %s',
            [booking_id]
        )
        return None
    
    def get_all_outstanding_bookings(self):
        outstanding_bookings = self._connection.execute(
                                'SELECT users.username, places.era, bookings.booking_date, bookings.booking_id ' \
                                'FROM bookings ' \
                                'JOIN users ON bookings.booker = users.user_id ' \
                                'JOIN places ON bookings.place_in_time = places.place_id ' \
                                'WHERE bookings.booked = False;')
        return outstanding_bookings
    
    def check_date_is_available(self, place_id):
        rows = self._connection.execute(
                                'SELECT users.username, places.era, bookings.booking_date, bookings.booking_id ' \
                                'FROM bookings ' \
                                'JOIN users ON bookings.booker = users.user_id ' \
                                'JOIN places ON bookings.place_in_time = places.place_id ' \
                                'WHERE bookings.booked = True' \
                                ' AND places.place_id = %s;', [place_id])
        unavailable_dates = [row['booking_date'] for row in rows]
        return unavailable_dates
    
    def delete_booking(self, booking_id):
        self._connection.execute(
            'DELETE FROM bookings WHERE booking_id = %s;', [booking_id]
        )
        return None