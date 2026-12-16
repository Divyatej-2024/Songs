from playwright.sync_api import Page, expect

def test_focus_timer_and_reset(page: Page):
    page.route("**/*", lambda route: route.continue_() if route.request.url.startswith("http://127.0.0.1:8080/") else route.abort())
    page.clock.install()
    page.goto("http://127.0.0.1:8080/")
    page.locator("#focusTime").fill("1")
    page.locator("#breakTime").fill("2")
    page.get_by_role("button", name="Reset", exact=True).click()
    expect(page.locator("#timer")).to_have_text("1:00")
    page.get_by_role("button", name="Start", exact=True).click()
    page.clock.run_for(60_000)
    expect(page.locator("#timer-phase")).to_have_text("Break")
    expect(page.locator("#timer")).to_have_text("2:00")
    page.get_by_role("button", name="Start", exact=True).click()
    page.clock.run_for(1_000)
    page.get_by_role("button", name="Pause", exact=True).click()
    expect(page.locator("#timer")).to_have_text("1:59")
