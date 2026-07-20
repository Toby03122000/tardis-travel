from playwright.sync_api import Page, expect
from lib.database_connection import DatabaseConnection

# """
# When I test template new_booking page
# The page template returns expected title
# """
# def test_new_booking_has_title(page: Page, test_web_address):
#     page.goto(f"http://{test_web_address}/bookings/new/1?")
#     expect(page.locator("h2")).to_have_text("Destination era", timeout=10000)

"""
When I test /bookings/new GET route
I get the details of the booking back
"""
def test_get_place_details_for_booking(page: Page, db_connection, test_web_address):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")
    
    page.goto(f"http://{test_web_address}/bookings/new/1?")
    booking_details = page.locator("section#place-details")

    expected_booking_era = "Era: 1900"
    expected_booking_description = "test description"
    expected_booking_price = "Price per night: £200"
    expected_booking_dates = "Availability:\n1900-01-15 to 1900-01-16"
    expected_booking_place_owner = "Host ID: 1"

    actual_booking_era = booking_details.locator("p#era").inner_text()
    actual_booking_description = booking_details.locator("h3").inner_text()
    actual_booking_price = booking_details.locator("p#price").inner_text()
    actual_booking_date = booking_details.locator("p#dates").inner_text()
    actual_booking_place_owner = booking_details.locator("p#owner").inner_text()

    assert actual_booking_era == expected_booking_era
    assert actual_booking_description == expected_booking_description
    assert actual_booking_price == expected_booking_price
    assert actual_booking_date == expected_booking_dates
    assert actual_booking_place_owner == expected_booking_place_owner

"""
When I test /bookings/new POST route by filling in the form
The newly listed request is added to database
"""
def test_create_new_booking(page: Page, db_connection, test_web_address):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    db_connection.seed("seeds/test_bookings.sql")

    page.goto(f"http://{test_web_address}/bookings/new/1?")

    page.get_by_placeholder("Booker ID").fill("2")
    page.get_by_label("Booking date").fill("1900-01-15")

    with page.expect_navigation():
        page.get_by_role("button", name="Request to Book").click()

    rows = db_connection.execute(
        "SELECT * FROM bookings WHERE place_in_time = %s AND booking_date = %s",
        [1, "1900-01-15"]
    )

    assert len(rows) == 1
    assert rows[0]["place_in_time"] == 1
    assert rows[0]["booker"] == 1
    assert str(rows[0]["booking_date"]) == "1900-01-15"