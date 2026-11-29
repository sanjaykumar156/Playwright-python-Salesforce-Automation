# Salesforce Playwright Python Framework

A pytest-based Playwright automation framework for Salesforce smoke tests.

## Setup

```bash
source .venv/bin/activate
pip install -r requirements.txt
playwright install
cp .env.example .env
```

Add your Salesforce credentials to `.env`:

```text
SALESFORCE_BASE_URL=https://your-org.my.salesforce.com/
SALESFORCE_USERNAME=your-username
SALESFORCE_PASSWORD=your-password
```

## Run tests

```bash
pytest
pytest -m smoke
pytest --browser=firefox
```

HTML reports are generated at `reports/report.html`. Failed test screenshots are stored in `reports/screenshots/`.

## Structure

- `pages/` — page objects
- `tests/` — pytest test cases
- `config/` — environment configuration
- `conftest.py` — shared fixtures and failure screenshots
- `pytest.ini` — pytest defaults and HTML reporting
