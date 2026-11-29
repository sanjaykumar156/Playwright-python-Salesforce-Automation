from pathlib import Path

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()

AUTH_STATE = Path("auth/salesforce.json")

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://quesscrop-dev-ed.trailblaze.my.salesforce.com/")

    print("Login manually and complete Salesforce verification, if shown.")
    print("Wait until Salesforce Lightning loads, then press Enter here.")
    input()

    if "/lightning/" not in page.url:
        print("Warning: The current page is not a Lightning URL.")
        print("Only press Enter after login has completed.")

    AUTH_STATE.parent.mkdir(parents=True, exist_ok=True)
    context.storage_state(path=str(AUTH_STATE))

    print(f"Salesforce login state saved to: {AUTH_STATE}")
    browser.close()
