from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username: Locator = page.locator("#username")
        self.password: Locator = page.locator("#password")
        self.login_button: Locator = page.locator("#Login")

    def open_login_page(self, base_url: str) -> None:
        self.open(base_url)

    def login(self, username: str, password: str) -> None:
        self.wait_for_visible(self.username)
        self.fill(self.username, username)
        self.click(self.login_button)

        self.wait_for_visible(self.password)
        self.fill(self.password, password)
        self.click(self.login_button)
