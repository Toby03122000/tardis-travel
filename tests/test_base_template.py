from playwright.sync_api import expect

"""
test that the footer is displayed correctly
"""
def test_footer_displays(page, test_web_address):
    page.goto(f"http://{test_web_address}/")
    footer = page.locator(".footer-text")
    expect(footer).to_have_text('TARDIS TRAVEL \n Every era, your adventure')

"""
test that the navbar is displayed correctly
"""
def test_navbar_displays(page, test_web_address):
    page.goto(f"http://{test_web_address}/")
    navbar = page.locator(".header-title")
    expect(navbar).to_have_text('TARDIS TRAVEL')

"""
test that the home page link in navbar loads the homepage
"""
def test_navbar_homepage_link(page, test_web_address):
    page.goto(f"http://{test_web_address}/")
    page.get_by_role("link", name="Home").click()
    p_tag = page.locator("h1")
    expect(p_tag).to_have_text("Every era, your adventure")

"""
test that the create user page link in navbar loads the correct page
"""
def test_navbar_homepage_link(page, test_web_address):
    page.goto(f"http://{test_web_address}/users")
    page.get_by_role("link", name="Sign Up").click()
    h1_tag = page.locator("h1")
    expect(h1_tag).to_have_text("Sign Up")

