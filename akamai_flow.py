import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth

MELBET_URL = "https://melbet-ma.com/en/games/apple-of-fortune"

def main():
    captured = {"entry": None, "js": None, "jwsh": None, "ws": [], "abck": ""}

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            user_data_dir="/tmp/chrome_profile",
            headless=True,
            args=["--disable-blink-features=AutomationControlled", "--no-sandbox", "--disable-dev-shm-usage"],
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800},
            locale="en-US",
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        Stealth().apply_stealth_sync(page)

        def on_request(req):
            u = req.url
            if "ionizhyqudl.link/entry?params=" in u and not captured["entry"]:
                captured["entry"] = u
                print("ENTRY FOUND:", u[:120])
            if "ionizhyqudl.link" in u and ".js" in u and not captured["js"]:
                captured["js"] = u
                print("JS FOUND:", u)

        page.on("request", on_request)
        page.goto(MELBET_URL, wait_until="domcontentloaded", timeout=90000)
        page.wait_for_timeout(8000)

        for label in ["Play", "DEMO", "Demo"]:
            try:
                btn = page.get_by_text(label, exact=False).first
                if btn.is_visible(timeout=2000):
                    btn.click()
                    page.wait_for_timeout(10000)
                    break
            except Exception:
                pass

        page.wait_for_timeout(15000)
        cookies = ctx.cookies()
        abck = next((c["value"] for c in cookies if c["name"] == "_abck"), "")
        captured["abck"] = abck
        print("_abck trusted:", "~0~" in abck)

        for frame in page.frames:
            try:
                jw = frame.evaluate("() => localStorage.getItem('jwsh') || sessionStorage.getItem('jwsh')")
                if jw and not captured["jwsh"]:
                    captured["jwsh"] = jw
            except Exception:
                pass

        captured["ws"] = page.evaluate("""() => performance.getEntriesByType('resource')
            .map(e => e.name)
            .filter(n => n.startsWith('wss://') || n.startsWith('ws://'))""")

        if captured["js"]:
            resp = ctx.request.get(captured["js"], timeout=30000)
            print("JS status:", resp.status)
            if resp.status == 200:
                Path("evo-game.chat.js").write_bytes(resp.body())

        Path("session.json").write_text(json.dumps(captured, indent=2), encoding="utf-8")
        print("SAVED session.json")
        ctx.close()

if __name__ == "__main__":
    main()
