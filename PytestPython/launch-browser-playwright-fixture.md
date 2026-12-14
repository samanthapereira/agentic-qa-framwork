## Playwright Fixtures

Reference: PytestPython\playwright\test_playwrightBasics.py

# Predefined Playwright Fixture

Playwright provides built-in fixtures that can be directly injected into test methods.

Example:

```python
def test_playwrightBasics(playwright):
    #playwright fixture is coming from pytest playwright package
    browser = playwright.chromium.launch(headless=False)
    #we launched the chromium engine which is headless
    context = browser.new_context()
    #opens one new incognito window
    page = context.new_page()
    #use the page to automate anything on the browser
    page.goto("https://rahulshettyacademy.com")
    # from the page we are using it to open a url
```

Here, `playwright` is a predefined fixture supplied by the Playwright-Pytest plugin.

Install:

```bash
pip install pytest-playwright
```

Common built-in Playwright fixtures:

| Fixture | Purpose |
|---------|---------|
| playwright | Access browser engines (Chromium, Firefox, WebKit) |
| browser | Browser instance |
| context | Browser context |
| page | Browser page/tab |

Example:

```python explicitly declare the import so its readable from where it is coming 
from playwright.sync_api import Page
def test_login(page: Page):
    page.goto("https://example.com")
```

```python can also be written without explicit declaration
def test_login(page):
    page.goto("https://example.com")
```

In this case, `page` is automatically created by the Playwright fixture.
