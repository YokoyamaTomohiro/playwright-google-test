from playwright.sync_api import Page, expect

def test_open_google(page: Page):
    page.goto("https://google.com")
    expect(page).to_have_title("Google")
    page.pause()
