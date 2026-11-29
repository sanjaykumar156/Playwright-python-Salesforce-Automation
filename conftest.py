from pathlib import Path

import pytest

from config.settings import settings

SALESFORCE_AUTH_STATE = Path("auth/salesforce.json")


@pytest.fixture(scope="session")
def browser_context_args() -> dict[str, object]:
    if SALESFORCE_AUTH_STATE.exists():
        return {"storage_state": str(SALESFORCE_AUTH_STATE)}

    return {}


@pytest.fixture(scope="session")
def salesforce_auth_state() -> Path:
    return SALESFORCE_AUTH_STATE


@pytest.fixture(scope="session")
def browser_name(pytestconfig: pytest.Config) -> str:
    browser = pytestconfig.getoption("browser")
    return browser or settings.browser_name


@pytest.fixture(scope="session")
def browser_type_launch_args(
    pytestconfig: pytest.Config,
) -> dict[str, object]:
    headed = pytestconfig.getoption("headed")
    cli_slow_mo = pytestconfig.getoption("slowmo")

    return {
        "headless": False if headed else settings.headless,
        "slow_mo": cli_slow_mo if cli_slow_mo is not None else settings.slow_mo,
    }


@pytest.fixture(scope="session")
def base_url() -> str:
    return settings.base_url


@pytest.fixture(scope="session")
def salesforce_credentials() -> tuple[str, str]:
    return settings.username, settings.password


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    outcome = yield
    report = outcome.get_result()

    if report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            screenshot_dir = Path("reports/screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            page.screenshot(
                path=str(screenshot_dir / f"{item.name}.png"),
                full_page=True,
            )
