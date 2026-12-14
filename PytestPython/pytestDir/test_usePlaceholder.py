from playwright.sync_api import Page, expect
import time

def test_hideAndShowFunctionality(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).not_to_be_visible()
    page.get_by_role("button", name="Show").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
