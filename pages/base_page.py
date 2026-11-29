from playwright.sync_api import Locator, Page, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, url: str) -> None:
        self.page.goto(url)

    def navigate(self, url: str) -> None:
        self.open(url)

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.fill(value)

    def get_text(self, locator: Locator) -> str:
        return locator.inner_text()

    def wait_for_visible(self, locator: Locator) -> None:
        locator.wait_for(state="visible")

    def expect_url(self, url: str) -> None:
        expect(self.page).to_have_url(url)

    def expect_title(self, title: str) -> None:
        expect(self.page).to_have_title(title)
