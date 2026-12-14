from playwright.sync_api import Page, expect


def test_playwrightBasics(playwright):
    print("This is Playwright Basics test")
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com")


#chromium headless mode, 1 single context
def test_playwrightShortCut(page:Page):
    page.goto("https://rahulshettyacademy.com")

# IMPORTANT CORE LOCATORS
# Css is .<classname> or #<idname> or tagname
# To run only below test:
# pytest -k test_coreLocators --headed
# For full log failure
# pytest -k test_coreLocators --headed -vv --tb=long
def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("Teacher")
    page.locator("#terms").check()
    page.get_by_role("button", name="sign In").click()
