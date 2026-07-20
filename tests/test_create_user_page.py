from playwright.sync_api import expect
from lib.user_repository import UserRepository
from lib.user import User
from lib.database_connection import DatabaseConnection

"""
test that the create user page loads and title is displayed
"""
def test_create_user_page_title_displays(page, test_web_address):
    page.goto(f"http://{test_web_address}/users")
    title = page.locator("h1")
    expect(title).to_have_text('Sign Up')

"""
test that the create user page loads and the username form field/s and button
are visible
"""
def test_create_user_form_fields_correct(page, test_web_address):
    page.goto(f"http://{test_web_address}/users")
    username_field = page.get_by_placeholder('Username')
    submit_button = page.get_by_role('button')
    expect(username_field).to_be_visible()
    expect(submit_button).to_be_visible()

"""
test that the create user form succesfully adds a user to the database
"""
def test_create_user_form_adds_to_database(page, test_web_address, db_connection):
    db_connection.connect()
    db_connection.seed("seeds/database_schema.sql")
    db_connection.seed('seeds/test_users.sql')
    assert UserRepository(db_connection).all() == [User(1, "Test User")]
    page.goto(f"http://{test_web_address}/users")
    field = page.get_by_placeholder('Username')
    field.fill('Test User 2')
    expect(field).to_have_value('Test User 2')
    page.get_by_role('button', name='Submit').click()
    assert UserRepository(db_connection).all() == [
        User(1, "Test User"), 
        User(2, 'Test User 2')
        ]