from playwright.sync_api import Page, expect
from lib.database_connection import DatabaseConnection
from lib.place_repository import PlaceRepository
from lib.place import Place
from datetime import date


def test_get_places_page(page: Page, test_web_address):
    page.goto(f"http://{test_web_address}/places")
    h1_tag = page.locator("h1")
    expect(h1_tag).to_have_text("List Your Place In Time")


def test_create_new_place(page: Page, test_web_address):
    page.goto(f"http://{test_web_address}/places")
    page.get_by_placeholder("2045").fill("1984")
    page.get_by_placeholder("Ancient Rome").fill("1980s UK")
    page.get_by_placeholder("200").fill("150")
    page.locator('input[name="available_from"]').fill("2026-05-22")
    page.locator('input[name="available_to"]').fill("2026-12-31")
    page.locator('input[type="submit"]').click()
    page_text = page.locator("body")
    assert "1980s UK" in page_text.inner_text()

def test_create_place_button_visible(page: Page, test_web_address):
    page.goto(f"http://{test_web_address}/places")
    submit_button = page.get_by_role("button", name="Create Place")
    expect(submit_button).to_be_visible()

def test_place_form_fields_visible(page: Page, test_web_address):
    page.goto(f"http://{test_web_address}/places")
    expect(page.get_by_placeholder("2045")).to_be_visible()
    expect(page.get_by_placeholder("Ancient Rome")).to_be_visible()
    expect(page.get_by_placeholder("200")).to_be_visible()

def test_places_display_on_page(page: Page, test_web_address, db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    page.goto(f"http://{test_web_address}/places")
    expect(page.locator("body")).to_contain_text("test description")

def test_create_place_redirects_back_to_places_page(page: Page, test_web_address):
    page.goto(f"http://{test_web_address}/places")
    page.get_by_placeholder("2045").fill("1984")
    page.get_by_placeholder("Ancient Rome").fill("1980s UK")
    page.get_by_placeholder("200").fill("150")
    page.locator('input[name="available_from"]').fill("2026-05-22")
    page.locator('input[name="available_to"]').fill("2026-12-31")
    page.get_by_role("button", name="Create Place").click()
    assert page.url == f"http://{test_web_address}/places"

def test_create_new_place_adds_to_database(page: Page, test_web_address, db_connection):
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed("seeds/test_users.sql")
    db_connection.seed("seeds/test_places.sql")
    assert PlaceRepository(db_connection).all() == [
        Place(1900, 'test description', 200, date(1900, 1, 15), date(1900, 1, 16), 1, 1),
        Place(1800, 'test description 1', 100, date(1800, 3, 20), date(1800, 3, 21), 1, 2)
    ]
    page.goto(f"http://{test_web_address}/places")
    page.get_by_placeholder("2045").fill("1984")
    page.get_by_placeholder("Ancient Rome").fill("1980s UK")
    page.get_by_placeholder("200").fill("150")
    page.locator('input[name="available_from"]').fill("2026-05-22")
    page.locator('input[name="available_to"]').fill("2026-12-31")
    page.locator('input[type="submit"]').click()
    expect(page.locator("body")).to_contain_text("1980s UK")
    assert PlaceRepository(db_connection).all() == [
        Place(1900, 'test description', 200, date(1900, 1, 15), date(1900, 1, 16), 1, 1),
        Place(1800, 'test description 1', 100, date(1800, 3, 20), date(1800, 3, 21), 1, 2),
        Place(1984, '1980s UK', 150, date(2026, 5, 22), date(2026, 12, 31), 1, 3)
    ]