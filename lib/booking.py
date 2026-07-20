class Booking:

    def __init__(self, place_in_time, booker, booking_date, booked=False, booking_id=None):
        self.place_in_time = place_in_time
        self.booker = booker
        self.booked = booked
        self.booking_date = booking_date
        self.booking_id = booking_id

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
    def __repr__(self):
        return f"Booking({self.booking_id}, {self.place_in_time}, {self.booker}, {self.booked}, {self.booking_date})"