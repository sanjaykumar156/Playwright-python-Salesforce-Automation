import re
from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.app_launcher: Locator = page.locator(
            "button[title='App Launcher'], "
            "button[aria-label='App Launcher'], "
            "div[role='button'][title='App Launcher']"
        ).first
        self.app_search: Locator = page.locator(
            "input[placeholder='Search apps and items...'], "
            "input[role='combobox']"
        ).first
        self.work_orders_result: Locator = page.get_by_text(
            "Work Orders", exact=True
        ).first
        self.work_orders_heading: Locator = page.get_by_role(
            "heading", name="Work Orders", exact=True
        )

    def open_home_page(self, base_url: str) -> None:
        self.open(base_url)

    def open_work_orders(self) -> None:
        self.wait_for_visible(self.app_launcher)
        self.click(self.app_launcher)

        self.wait_for_visible(self.app_search)
        self.fill(self.app_search, "Work Orders")

        self.wait_for_visible(self.work_orders_result)
        self.click(self.work_orders_result)

    def verify_work_orders_page(self) -> None:
        expect(self.page).to_have_url(re.compile(r".*/lightning/o/WorkOrder/.+"))
        self.wait_for_visible(self.work_orders_heading)
