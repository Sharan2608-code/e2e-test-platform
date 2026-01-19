class LoginPage:
    def __init__(self, page):
        """
        Constructor
        page = Playwright page object
        """
        self.page = page

        # Locators (single source of truth)
        self.username_input = "#user-name"
        self.password_input = "#password"
        self.login_button = "#login-button"

    def load(self, base_url):
        """Open login page"""
        self.page.goto(base_url)

    def login(self, username, password):
        """Perform login action"""
        self.page.fill(self.username_input, username)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)
