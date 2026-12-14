from playwright.sync_api import Page, expect
import time

def test_AlertFrameValidation(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    def handle_dialog(dialog):
        #time.sleep(5)
        assert "Hello , Are you sure you want to confirm?" in dialog.message
        dialog.accept()

    page.on("dialog", handle_dialog)
    ###
    # to simplify you can write it as below in one line
    # page.on("dialog", lambda dialog: dialog.accept())
    # When the alert comes up it will be accepted
    ###
    page.get_by_role("button", name="Confirm").click()


    #iframe
    pageFrame = page.frame_locator("#courses-iframe")
    pageFrame.get_by_role("link", name="All Access plan").click()
    # body is for the entire iframes dom to be searched
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers")


def test_RicePriceHoverValidation(page: Page):
    priceColValue = 0
    #check price of rice to be 37 as the table is dynamic
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            priceColValue = index
            print(f"Price column value is {priceColValue}")
            break

    riceRow = page.locator("tr").filter(has_text="Rice")
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")

    #Hover mouse and handle menu
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.get_by_role("button", name="Mouse Hover").hover()
    page.get_by_role("link", name= "Top").click()


def test_dropDownSelection(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#dropdown-class-example").select_option("Option2")
    time.sleep(5)
