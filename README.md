# QA Automation Testing Suite

Automated regression suite for an e-commerce web app, built with **Python, Selenium WebDriver and pytest** using the **Page Object Model**.

**Application under test:** [SauceDemo](https://www.saucedemo.com), a public demo store built for test-automation practice.

## What it covers

| Area | Tests | Highlights |
|---|---|---|
| Login | 9 | valid login, 5 invalid-input cases (parametrized), locked-out user, logout, protected-route access |
| Inventory | 5 | product count, sort by name and price in both directions |
| Cart | 6 | add/remove, badge count, cart contents, persistence |
| Checkout | 6 | end-to-end purchase, order-total math, form validation (parametrized) |

**26 test cases** in total. Tests are tagged `smoke`, `regression` and `negative`.

## Design decisions

- **Page Object Model:** locators and page actions live in `pages/`; tests contain only intent and assertions. If the UI changes, one file changes, not twenty tests.
- **Explicit waits only:** no `time.sleep()`. `BasePage` wraps `WebDriverWait` so tests don't flake on timing.
- **Independent tests:** each test gets a fresh browser and logs in through a fixture, so tests can run in any order or in parallel.
- **Data-driven:** `pytest.mark.parametrize` covers many input cases without duplicated code. Test data lives in `utils/data.py`.
- **Failure evidence:** on failure, a screenshot is saved to `reports/screenshots/` and embedded in the HTML report.
- **CI-ready:** GitHub Actions workflow runs the regression suite headless on every push and uploads the report.

## Project structure

```
qa-automation-suite/
├── config/settings.py      # base URL, timeouts
├── pages/                  # Page Objects (base, login, inventory, cart, checkout)
├── tests/                  # test_login / inventory / cart / checkout
├── utils/data.py           # test data
├── conftest.py             # driver, page fixtures, screenshot-on-failure hook
├── pytest.ini              # markers, HTML report config
├── requirements.txt
└── .github/workflows/ci.yml
```

## Setup and run

Requires Python 3.9+ and Google Chrome. Selenium 4 downloads the matching driver automatically.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest                             # full suite, visible browser
pytest --headless                  # no browser window
pytest -m smoke                    # critical-path checks only
pytest -m negative                 # error-handling checks only
pytest -n 4 --headless             # run 4 tests in parallel
pytest tests/test_cart.py -k badge # run a subset
```

After each run, open `reports/report.html` for results (with screenshots for failures).

## Possible next steps

- Cross-browser runs (Firefox, Edge) via a `--browser` option
- Allure reporting
- API-level setup to speed up login/cart preconditions
- Visual regression checks
