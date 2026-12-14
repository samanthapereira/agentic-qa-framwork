from playwright.sync_api import Page, Playwright, expect
import time


def test_wrongCredentials(page:Page):
    #page object by default is in Chromium headless mode
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning!")
    page.get_by_role("combobox").select_option("Teacher")
    page.locator("#terms").check()
    page.get_by_role("button", name="sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    #autowaits based on the element, no need to add explicit wait for the text to show up.
    #https://playwright.dev/python/docs/actionability - Assertions mentioned in this page will have auto wait for the element to be visible, enabled and stable before performing the action.


#running test in firefoxbrowser
def test_firefoxBrowser_WrongCredetials(playwright:Playwright):
    firefoxBrowser = playwright.firefox.launch(headless=False)
    page = firefoxBrowser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning!")
    page.get_by_role("combobox").select_option("Teacher")
    page.locator("#terms").check()
    page.get_by_role("button", name="sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

def test_loginCorrectCredentials(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("Teacher")
    page.locator("#terms").check()
    page.get_by_role("button", name="sign In").click()
    expect(page).to_have_url("https://rahulshettyacademy.com/angularpractice/shop")
