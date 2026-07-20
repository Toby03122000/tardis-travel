from playwright.sync_api import Page, expect
from lib.database_connection import DatabaseConnection

"""
When I test if bookings/new POST route redirect was successful
I get a redirect code 302 and page message says pending
"""
def test_new_booking_redirect_and_message(web_client, db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    
    response = web_client.post(
        '/bookings/new', 
        data={
            'place_in_time': 1,
            'booker' : 1,
            'booking_date': '1900-01-16'
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Booking pending confirmation" in response.data
