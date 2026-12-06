"""Test the Math Lab gallery and residue experiment using a local Pages build."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright


EXAMPLES = {
    4: ((0, 1, 2), (0, 2, 3)),
    5: ((0, 1, 2), (0, 2, 3)),
    6: ((0, 1, 4), (0, 2, 5)),
}


def counts(points, modulus):
    sums = [(x + y) % modulus for x in points for y in points]
    return [sums.count(r) for r in range(modulus)]


def check_browser():
    root = Path(__file__).resolve().parents[1] / "pages"
    handler = partial(SimpleHTTPRequestHandler, directory=root)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"))
                for width in (320, 390, 1024):
                    context = browser.new_context(
                        base_url=f"http://127.0.0.1:{server.server_port}",
                        viewport={"width": width, "height": 850},
                    )
                    page = context.new_page()
                    assert page.goto("/").ok
                    page.keyboard.press("Tab")
                    expect(page.get_by_role("link", name="Explorer la galerie")).to_be_focused()
                    page.keyboard.press("Enter")
                    expect(page.locator("#gallery")).to_be_focused()
                    expect(page.get_by_role("link", name="Ouvrir l’explorateur interactif")).to_be_visible()
                    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                    page.get_by_role("link", name="Expérience interactive").click()
                    module = page.get_by_label("Choisir un exemple")
                    expect(module).to_be_visible()
                    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                    for modulus, triplets in EXAMPLES.items():
                        module.select_option(str(modulus))
                        rows = page.locator("#profiles tr")
                        expect(rows).to_have_count(2)
                        for index, points in enumerate(triplets):
                            expect(rows.nth(index).locator("td")).to_have_text(
                                [str(value) for value in counts(points, modulus)],
                            )
                        verdict = "diffèrent" if modulus == 5 else "coïncident"
                        expect(page.locator("#verdict")).to_contain_text(verdict)
                    assert page.goto("/").ok
                    page.get_by_role("link", name="Ouvrir l’explorateur interactif").click()
                    expect(page.get_by_role("heading", name="Le cadran des quatre réponses")).to_be_visible()
                    expect(page.locator("#signature option")).to_have_count(7)
                    expect(page.locator("#triplets tr")).to_have_count(4)
                    page.locator("#answer1").select_option("yes")
                    page.locator("#answer2").select_option("no")
                    expect(page.locator("#triplets tr")).to_have_count(1)
                    expect(page.locator("#triplets tr th")).to_have_text("{0, 3, 4}")
                    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                    context.close()
                    print(f"Verified gallery navigation and all residue cases at {width}px")
                browser.close()
        finally:
            server.shutdown()


if __name__ == "__main__":
    check_browser()
