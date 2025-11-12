# tests/test_saucedemo_checkout.py
from pathlib import Path
from playwright.sync_api import Page, expect
import time

DEBUG_DIR = Path("debug_outputs")
DEBUG_DIR.mkdir(exist_ok=True)

def _save_debug(page: Page, name: str):
    png = DEBUG_DIR / f"{name}.png"
    html = DEBUG_DIR / f"{name}.html"
    try:
        page.screenshot(path=str(png))
    except Exception as e:
        print("Could not take screenshot:", e)
    try:
        html.write_text(page.content(), encoding="utf-8")
    except Exception as e:
        print("Could not save HTML:", e)
    print(f"Saved debug files: {png} , {html}")

def login(page: Page):
    """Login with the standard demo user, with defensive waits and debug on failure."""
    try:
        page.goto("https://www.saucedemo.com/", timeout=20000)
        page.wait_for_selector("#user-name", timeout=5000)
    except Exception as e:
        print("Error: page did not load or #user-name not found:", e)
        _save_debug(page, "login_page_not_loaded")
        raise

    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")

    # Click login and wait for inventory to appear (or capture error)
    page.click("#login-button")
    try:
        page.wait_for_url("**/inventory.html", timeout=8000)
    except Exception:
        if page.locator("h3[data-test='error']").count() > 0:
            err_text = page.locator("h3[data-test='error']").inner_text()
            print("Login error banner detected:", err_text)
            _save_debug(page, "login_error_banner")
            raise AssertionError("Login failed with error banner: " + err_text)
        else:
            page.press("#password", "Enter")
            try:
                page.wait_for_url("**/inventory.html", timeout=5000)
            except Exception as e2:
                print("Login still did not navigate after Enter:", e2)
                _save_debug(page, "login_no_navigation")
                raise

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html", timeout=10000)
    print("Login successful.")

def test_add_multiple_items_and_checkout(page: Page, browser_name: str):
    print(f"\n>>> Running on browser: {browser_name}")

    login(page)

    # wait for add-to-cart buttons to appear (defensive)
    page.wait_for_selector("button:has-text('Add to cart')", timeout=8000)
    add_buttons = page.locator("button:has-text('Add to cart')")

    # ensure at least 2 are available
    btn_count = add_buttons.count()
    assert btn_count >= 2, f"Expected at least 2 add-to-cart buttons, found {btn_count}"

    add_buttons.nth(0).click()
    add_buttons.nth(1).click()
    print("Added two items to cart.")

    page.click(".shopping_cart_link")
    expect(page).to_have_url("https://www.saucedemo.com/cart.html", timeout=5000)
    cart_items = page.locator(".cart_item")
    expect(cart_items).to_have_count(2)

    item_names = [cart_items.nth(i).locator(".inventory_item_name").inner_text() for i in range(2)]

    page.click("button:has-text('Checkout')")
    page.wait_for_selector("#first-name", timeout=5000)
    page.fill("#first-name", "Test")
    page.fill("#last-name", "Student")
    page.fill("#postal-code", "12345")
    page.click("input[type='submit']")  # Continue

    page.wait_for_url("**/checkout-step-two.html", timeout=5000)

    overview_items = page.locator(".cart_item .inventory_item_name")
    for name in item_names:
        assert overview_items.locator(f"text={name}").count() >= 1

    page.click("button:has-text('Finish')")
    page.wait_for_selector("text=THANK YOU FOR YOUR ORDER", timeout=5000)
    expect(page.locator("text=THANK YOU FOR YOUR ORDER")).to_be_visible()
    print("Order completed successfully!")

def test_remove_item_and_cart_empty(page: Page, browser_name: str):
    print(f"\n>>> Running on browser: {browser_name} (remove-item test)")

    login(page)
    page.wait_for_selector("button:has-text('Add to cart')", timeout=5000)
    page.locator("button:has-text('Add to cart')").first.click()

    page.click(".shopping_cart_link")
    expect(page.locator(".cart_item")).to_have_count(1, timeout=5000)

    page.locator("button:has-text('Remove')").first.click()

    page.wait_for_timeout(500)
    expect(page.locator(".cart_item")).to_have_count(0, timeout=5000)
    expect(page).to_have_url("https://www.saucedemo.com/cart.html", timeout=5000)
    print("Remove item test passed.")
