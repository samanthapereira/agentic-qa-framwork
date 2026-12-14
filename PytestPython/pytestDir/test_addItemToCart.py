from playwright.sync_api import Page, expect
from test_loginToShop import test_loginCorrectCredentials
import time


def login(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("Teacher")
    page.locator("#terms").check()
    page.get_by_role("button", name="sign In").click()
    page.wait_for_url("https://rahulshettyacademy.com/angularpractice/shop")

def test_AddToCart(page: Page):
    #Add iphoneX, Nokia Edge to cart -> verify 2 items in cart
    login(page)
    iphoneXProduct = page.locator("app-card").filter(has_text="iphone X")
    #4 locators returned by "app-card" tag, so filter by the text present
    iphoneXProduct.get_by_role("button", name="Add ").click()
    nokiaEdgeProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaEdgeProduct.get_by_role("button", name="Add ").click()
    expect(page.locator("a.nav-link.btn.btn-primary")).to_contain_text("2")
    #partial text matching. Complete text matching is to_have_text
    page.get_by_text("Checkout").click()
    # page.locator("a.nav-link.btn.btn-primary").click()
    # css is low priority
    expect(page.locator(".col-sm-8.col-md-6")).to_have_count(2)
    #https://playwright.dev/python/docs/test-assertions go through for playwright assertions
    time.sleep(10)
