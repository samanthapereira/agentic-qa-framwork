from playwright.sync_api import Page, expect
import time


def test_childWindowHandleValidation(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as newPage:
        page.get_by_role("link", name = "Free Access to InterviewQues/ResumeAssistance/Material").click()
        #opens new page
    childPage = newPage.value
    expect(childPage.get_by_text("Documents request")).to_be_visible()
    text = childPage.locator(".red").text_content()
    print(text)
    words = text.split("at")
    email = words[1].strip().split(" ")[0]
    breakpoint()
    print(email)
    assert email == "mentor@rahulshettyacademy.com"
