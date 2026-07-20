from playwright.sync_api import Page, expect
from lib.database_connection import DatabaseConnection
from lib.place_repository import PlaceRepository
from lib.place import Place
from datetime import date

def test_bookings_page_returns_200(page: Page, test_web_address):
    response = page.goto(f"http://{test_web_address}/bookings")
    assert response.status == 200

def test_bookings_page_returns_200_when_database_is_empty(db_connection, page: Page, test_web_address):
    db_connection.seed("seeds/database_schema.sql")
    response = page.goto(f"http://{test_web_address}/bookings")
    assert response.status == 200

def test_home_page_nav_bar_redirects_correctly_to_bookings_page(page: Page, test_web_address):
    page.goto(f"http://{test_web_address}/")
    page.get_by_role("link", name="Time Travel").click()
    assert page.url == f"http://{test_web_address}/bookings"

def test_bookings_page_button_1_redirects_to_bookings_new_page(page: Page, test_web_address, db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    page.goto(f"http://{test_web_address}/bookings")
    page.get_by_role("button", name="Book Space-Time").first.click()
    assert page.url == f"http://{test_web_address}/bookings/new/1?"

def test_bookings_page_button_2_redirects_to_bookings_new_page(page: Page, test_web_address, db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    page.goto(f"http://{test_web_address}/bookings")
    page.get_by_role("button", name="Book Space-Time").nth(1).click()
    assert page.url == f"http://{test_web_address}/bookings/new/2?"

def test_bookings_page_static_content_renders(page: Page, test_web_address):
    page.goto(f"http://{test_web_address}/bookings")
    expect(page.locator("#title")).to_have_text("Time Travel")
    expect(page.locator("#caption")).to_have_text("Welcome to the Bookings Page where you can book your next adventure in the space-time continuum!")

def test_bookings_page_database_content_renders(db_connection, page: Page, test_web_address):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    page.goto(f"http://{test_web_address}/bookings")
    expect(page.get_by_text("test description", exact=True)).to_be_visible()
    expect(page.get_by_text("test description 1", exact=True)).to_be_visible()
    expect(page.get_by_text("Era: 1900", exact=True)).to_be_visible()
    expect(page.get_by_text("Era: 1800", exact=True)).to_be_visible()
    expect(page.get_by_text("Price per night: £200", exact=True)).to_be_visible()
    expect(page.get_by_text("Price per night: £100", exact=True)).to_be_visible()
    expect(page.get_by_text("Host ID: 1", exact=True).first).to_be_visible()
    expect(page.get_by_text("Host ID: 1", exact=True).nth(1)).to_be_visible()
    expect(page.get_by_text("Availability:", exact=True).first).to_be_visible()
    expect(page.get_by_text("Availability:", exact=True).nth(1)).to_be_visible()
    expect(page.get_by_text("1900-01-15 to 1900-01-16")).to_be_visible()
    expect(page.get_by_text("1800-03-20 to 1800-03-21")).to_be_visible()

def test_bookings_page_create_method_adds_new_booking(db_connection, page: Page, test_web_address):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    place_repository = PlaceRepository(db_connection)
    new_place = Place(1700, 'test description 2', 150, date(1700, 8, 20), date(1700, 8, 21), 1)
    place_repository.create(new_place)
    page.goto(f"http://{test_web_address}/bookings")
    page.wait_for_load_state("load")
    expect(page.get_by_text("test description 2", exact=True)).to_be_visible()
    expect(page.get_by_text("Era: 1700", exact=True)).to_be_visible()
    expect(page.get_by_text("Price per night: £150", exact=True)).to_be_visible()
    expect(page.get_by_text("Host ID: 1", exact=True).nth(2)).to_be_visible()
    expect(page.get_by_text("Availability:", exact=True).nth(2)).to_be_visible()
    expect(page.get_by_text("1700-08-20 to 1700-08-21")).to_be_visible()