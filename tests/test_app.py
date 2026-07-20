from playwright.sync_api import Page, expect

# Tests for your routes go here

"""
We can render the index page
"""
def test_get_index(page, test_web_address):
    page.goto(f"http://{test_web_address}/")
    h_tag = page.locator("h1")
    expect(h_tag).to_have_text("Every era, your adventure")

def test_get_places_route(web_client):
    response = web_client.get('/places')
    assert response.status_code == 200
    assert '<form method="POST" action="/places">' in response.data.decode('utf-8')


def test_create_place_post(web_client):
    response = web_client.post('/places', data={
        'era': '1850',
        'place_description': 'Victorian London',
        'price': '300',
        'available_from': '2026-05-22',
        'available_to': '2026-12-31'
    })
# ================= CREATE USER ROUTES TESTS ======================= #

"""
test create user route
"""
def test_create_user(web_client):
    response = web_client.get('/users')
    assert response.status_code == 200
    assert '<form method="POST" action="/users">' in response.data.decode('utf-8')

"""
test create user route for post request
"""
def test_create_user_post(web_client):
    response = web_client.post('/users', 
                            data={'username': ' test'})
    assert response.status_code == 302

# ================= UPDATE BOOKING STATUS ROUTES TESTS ======================= #

"""
test update booking route
"""
def test_update_booking(web_client):
    response = web_client.get('/bookings/status')
    assert response.status_code == 200
    assert '<form method="POST" action="/bookings/status">' in response.data.decode('utf-8')

"""
test update booking route for post request
"""
def test_update_booking_post(web_client):
    response = web_client.post('/bookings/status', 
                            data={'booking_ids': ['(17, 1800, datetime.date(2026, 5, 27))']})
    assert response.status_code == 302