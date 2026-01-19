from ui.pages.login_page import LoginPage


def test_login(page, config):
    login_page = LoginPage(page)

    # Open application
    login_page.load(config["base_url"])

    # Perform login
    login_page.login(config["username"], config["password"])

    # Assertion
    assert "inventory" in page.url
