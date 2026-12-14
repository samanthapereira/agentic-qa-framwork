from playwright.sync_api import Page, expect, Playwright

# 1. Go to `google.com` and search for `amazon`.
# 2. if amazon is present
# 3. Click the `amazon.com` result.
# 4. Search Amazon for `iphone 17`; print the autosuggest list and its count.
# 5. Select the 7th suggestion.
# 6. Page forward through results twice (click **Next** twice), validating the correct page is shown after each click.
# 7. Scroll to the bottom and click the last **Add to Cart** button on the page.
# 8. Validate the cart updates.
# 9. Close the browser.

def test_e2eTest(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    #update chromium to firefox to run it on firefox
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://amazon.com")
    page.locator("#twotabsearchtextbox").fill("iphone 17")
    left_suggestions = page.locator(
        ".left-pane-results-container > div"
    )
    expect(page.locator("#sac-suggestion-row-7")).to_be_visible()
    assert left_suggestions.count() >= 7
    page.locator("#sac-suggestion-row-7").click()
    #first click on Next
    page.get_by_role("button", name="Next").click()
    expect(page.locator(".s-pagination-selected")).to_have_text("2")
    #second click on Next
    page.get_by_role("button", name = "Next").click()
    expect(page.locator(".s-pagination-selected")).to_have_text("3")
    #Add to cart
    last_cart = page.get_by_role("button", name="Add to cart", exact=True).last
    last_cart.scroll_into_view_if_needed()
    last_cart.click()
    #validate count is 1 in cart
    expect(page.locator("#nav-cart-count")).to_have_text("1")
