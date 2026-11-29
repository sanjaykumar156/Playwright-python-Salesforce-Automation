from pathlib import Path

import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.home_page import HomePage


@pytest.mark.smoke
def test_verify_login_url(
    page: Page,
    base_url: str,
    salesforce_auth_state: Path,
) -> None:
    if salesforce_auth_state.exists():
        pytest.skip("Authenticated session is active; login page is not displayed")

    login_page = LoginPage(page)
    login_page.open_login_page(base_url)
    login_page.expect_url(base_url)


@pytest.mark.smoke
def test_verify_login_title(
    page: Page,
    base_url: str,
    salesforce_auth_state: Path,
) -> None:
    if salesforce_auth_state.exists():
        pytest.skip("Authenticated session is active; login page is not displayed")

    login_page = LoginPage(page)
    login_page.open_login_page(base_url)
    login_page.expect_title("Login | Salesforce")


@pytest.mark.smoke
def test_successful_login(
    page: Page,
    base_url: str,
    salesforce_credentials: tuple[str, str],
    salesforce_auth_state: Path,
) -> None:
    page.goto(base_url)

    if salesforce_auth_state.exists():
        page.wait_for_url("**/lightning/**", timeout=30_000)
        return

    username, password = salesforce_credentials
    if not username or not password:
        pytest.skip("Set SALESFORCE_USERNAME and SALESFORCE_PASSWORD or save the Salesforce login state")

    login_page = LoginPage(page)
    login_page.open_login_page(base_url)
    login_page.login(username, password)

    page.wait_for_url("**/lightning/**", timeout=30_000)


@pytest.mark.smoke
def test_navigate_to_work_orders(
    page: Page,
    base_url: str,
    salesforce_credentials: tuple[str, str],
    salesforce_auth_state: Path,
) -> None:
    page.goto(base_url)

    if not salesforce_auth_state.exists():
        username, password = salesforce_credentials
        if not username or not password:
            pytest.skip("Set SALESFORCE_USERNAME and SALESFORCE_PASSWORD or save the Salesforce login state")

        login_page = LoginPage(page)
        login_page.open_login_page(base_url)
        login_page.login(username, password)

    page.wait_for_url("**/lightning/**", timeout=30_000)

    home_page = HomePage(page)
    home_page.open_work_orders()
    home_page.verify_work_orders_page()