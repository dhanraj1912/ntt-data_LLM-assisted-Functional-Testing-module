from behave import given, when, then
from behave import use_step_matcher
from playwright.sync_api import sync_playwright

use_step_matcher("re")

# ================= GIVEN =================

@given(r".*login page.*")
def step_given(context):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=False)
    context.page = context.browser.new_page()
    context.page.goto("https://example.com")


# ================= WHEN =================

@when(r".*")
def step_when(context):
    pass


# ================= THEN =================

@then(r".*")
def step_then(context):
    assert context.page is not None
