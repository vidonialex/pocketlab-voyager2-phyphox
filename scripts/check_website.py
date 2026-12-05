#!/usr/bin/env python3
"""Browser-Smoke-Test für die öffentliche GitHub-Pages-Startseite (lokaler Checkout)."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent.parent
SITE = BASE / "docs" / "index.html"
OUT = BASE / "website_screenshots"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            assert values["id"] not in self.ids, values["id"]
            self.ids.add(values["id"])
        for attr in ("href", "src"):
            if values.get(attr):
                self.urls.append(values[attr])


def static_checks():
    parser = Links()
    parser.feed(SITE.read_text(encoding="utf-8"))
    for ref in parser.urls:
        parsed = urlsplit(ref)
        if parsed.scheme or parsed.netloc:
            continue
        if parsed.path:
            assert (SITE.parent / unquote(parsed.path)).is_file(), ref
        if parsed.fragment:
            assert parsed.fragment in parser.ids, ref
    assert len(parser.urls) >= 30
    return len(parser.urls)


def browser_checks():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        for label, width, height in (("desktop", 1280, 900), ("mobile", 390, 844)):
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.goto(SITE.as_uri())
            assert page.title().startswith("PocketLab Voyager 2")
            assert page.locator("h1").count() == 1
            assert page.locator("#downloads a.button").count() == 2
            assert page.locator("#offline-v098-image").evaluate("(el) => el.complete && el.naturalWidth > 0")
            assert page.locator("#counter-v098").inner_text() == "Code 1 von 11"
            assert page.locator("#prev-v098").is_disabled()
            page.locator("#next-v098").click()
            assert page.locator("#counter-v098").inner_text() == "Code 2 von 11"
            assert "QR_02_von_11.png" in page.locator("#offline-v098-image").get_attribute("src")
            page.locator("#viewer-v098").focus()
            page.keyboard.press("ArrowLeft")
            assert page.locator("#counter-v098").inner_text() == "Code 1 von 11"
            page.locator("#historische-versionen > summary").click()
            assert page.locator("#historische-versionen table tbody tr").count() == 3
            page.locator(".historic-qr > summary").click()
            page.locator("#next").click()
            assert page.locator("#qr-counter").inner_text() == "Code 2 von 13"
            assert "QR_02_von_13.png" in page.locator("#offline-code").get_attribute("src")
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), f"horizontal overflow: {label}"
            assert not errors, errors
            page.locator("#historische-versionen > summary").click()
            page.screenshot(path=str(OUT / f"website-{label}.png"), full_page=True)
            page.close()
        browser.close()


if __name__ == "__main__":
    print(f"PASS: {static_checks()} HTML links and anchors")
    browser_checks()
    print("PASS: responsive desktop/mobile, both QR viewers, keyboard, archive, no JavaScript errors")
