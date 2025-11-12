# tests/test_todomvc.py
from playwright.sync_api import Page

def test_add_and_complete_todos(page: Page):
    page.goto("https://demo.playwright.dev/todomvc")

    # add two todos
    page.fill(".new-todo", "Learn Playwright")
    page.press(".new-todo", "Enter")
    page.fill(".new-todo", "Practice Python")
    page.press(".new-todo", "Enter")

    # assert we have two todos
    todos = page.locator(".todo-list li")
    assert todos.count() == 2

    # verify first todo text
    assert todos.nth(0).inner_text().strip() == "Learn Playwright"

    # mark first todo complete and verify class 'completed'
    todos.nth(0).locator(".toggle").click()
    assert "completed" in (todos.nth(0).get_attribute("class") or "")
