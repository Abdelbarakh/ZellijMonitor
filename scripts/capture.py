"""Browser smoke test and actual visual artifacts for both system themes."""

import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8513"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts"
OUT.mkdir(exist_ok=True)


def capture(browser, scheme, mobile=False):
    width, height = (430, 932) if mobile else (1440, 1300)
    page = browser.new_page(viewport={"width": width, "height": height}, color_scheme=scheme)
    page.goto(URL)
    page.get_by_role("heading", name="ZellijMonitor").wait_for(timeout=30000)
    page.get_by_text("48", exact=True).first.wait_for(timeout=20000)
    page.get_by_role("heading", name="Event history").wait_for(timeout=20000)
    page.wait_for_timeout(700)
    page.screenshot(path=str(OUT / f"{'mobile' if mobile else 'desktop'}-{scheme}.png"))
    page.get_by_role("button", name="Record mock event").click()
    page.get_by_text("49", exact=True).first.wait_for(timeout=20000)
    page.close()


process = subprocess.Popen(
    [sys.executable, "-m", "streamlit", "run", "app.py",
     "--server.address", "127.0.0.1", "--server.port", "8513"],
    cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)
try:
    for _ in range(60):
        try:
            urllib.request.urlopen(f"{URL}/_stcore/health", timeout=1)
            break
        except OSError:
            time.sleep(.5)
    else:
        raise RuntimeError("Streamlit health check timed out")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH"),
        )
        for theme in ("light", "dark"):
            for mobile in (False, True):
                capture(browser, theme, mobile)
        browser.close()
finally:
    process.terminate()
    process.wait(timeout=10)
