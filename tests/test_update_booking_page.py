from playwright.sync_api import expect
from lib.booking_repository import BookingRepository

"""
test that the update booking page loads and title is displayed
"""
def test_update_booking_page_title_displays(page, test_web_address):
    page.goto(f"http://{test_web_address}/bookings/status")
    title = page.locator("h1")
    expect(title).to_have_text('Confirm requested bookings')

"""
test that the update booking page displays all unconfirmed booking requests
"""
def test_unconfirmed_bookings_displayed(page, test_web_address, db_connection):
    db_connection.connect()
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    page.goto(f"http://{test_web_address}/bookings/status")
    place_in_time = page.locator('.place').first
    booking_date = page.locator('.date').first
    place_owner = page.locator('.owner').first
    expect(place_in_time).to_have_text('1900')
    expect(booking_date).to_have_text('16/1/1900')
    expect(place_owner).to_have_text('Test User')

"""
test that submitting the confirm selected bookings page changes the 
selected booked value to True
"""
def test_unconfirmed_booking_can_be_confirmed(page, test_web_address, db_connection):
    db_connection.connect()
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    booking_repository = BookingRepository(db_connection)
    unconfirmed_bookings_before_post = booking_repository.get_all_outstanding_bookings()
    assert len(unconfirmed_bookings_before_post) == 1
    page.wait_for_load_state("load")
    page.goto(f"http://{test_web_address}/bookings/status")
    page.locator('.confirm_checkbox').click()
    page.get_by_role('button', name='Save Changes').click()
    unconfirmed_bookings_after_post = booking_repository.get_all_outstanding_bookings()
    assert len(unconfirmed_bookings_after_post) == 0




