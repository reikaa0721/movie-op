from playwright.sync_api import sync_playwright
from pathlib import Path
import sys

url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:4098"
with sync_playwright() as w:
    b = w.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    for width, height in [(1366, 900), (390, 844)]:
        p = b.new_page(viewport=dict(width=width, height=height))
        p.goto(url, wait_until="domcontentloaded")
        p.screenshot(path=f"/tmp/site{width}.jpg")
        assert p.evaluate("document.body.scrollWidth<=innerWidth")
        p.click("#play")
        p.wait_for_function("video.currentTime>0.05", timeout=14000)
        p.evaluate("video.pause();video.currentTime=71")
        p.wait_for_function(
            "!video.seeking && video.readyState>1 && video.currentTime>70"
        )
        print(
            width,
            p.evaluate(
                "[video.currentTime,video.paused,video.duration,video.videoWidth]"
            ),
        )
        p.evaluate("video.requestFullscreen()")
        p.wait_for_function("document.fullscreenElement===video")
        p.evaluate("document.exitFullscreen()")
        p.close()
    b.close()
