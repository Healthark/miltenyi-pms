from playwright.sync_api import Page


class LoginPage:
    URL = "/login"

    def __init__(self, page: Page):
        self.page = page
        self.email = page.get_by_role("textbox", name="Email address")
        self.password = page.get_by_role("textbox", name="Password", exact=True)
        self.error = page.get_by_role("alert")

    def open(self):
        self.page.goto(self.URL)
        return self

    def login(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.password.press("Enter")