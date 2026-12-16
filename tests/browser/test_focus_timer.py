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


def test_audio_failure_is_reported_without_uncaught_exception(page: Page):
    page.add_init_script("HTMLMediaElement.prototype.play = function () { return Promise.reject(new Error('simulated unavailable audio')); };")
    page.route("**/*", lambda route: route.continue_() if route.request.url.startswith("http://127.0.0.1:8080/") else route.abort())
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto("http://127.0.0.1:8080/")
    page.get_by_role("button", name="Play / Pause").click()
    expect(page.locator("#audio-status")).to_contain_text("Audio could not play")
    assert errors == []
