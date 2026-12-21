"""넓은 화면(1440px) · 휴대폰(390px) 스크린샷을 찍고, 가로 스크롤 · 깨진 이미지 · 콘솔 오류를 센다.

쓰는 법: npx next build 뒤에
    python qa/shots.py            # out/ 폴더를 임시 서버로 띄워서 찍는다
    python qa/shots.py https://ayla-seoan.github.io/seoan-portfolio   # 배포 주소를 찍는다
결과: qa/shots/*.png + 화면에 점검 요약
"""
import http.server
import socketserver
import sys
import threading
from functools import partial
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "qa" / "shots"
PAGES = ["/", "/cases/aniwhere-1/", "/cases/aniwhere-2/", "/process/", "/no-such-page/"]
SIZES = {"desk": (1440, 900), "mob": (390, 844)}


def serve_out() -> str:
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):  # 접속 기록은 찍지 않는다
            pass

    handler = partial(QuietHandler, directory=str(ROOT / "out"))

    class Quiet(socketserver.TCPServer):
        allow_reuse_address = True

    httpd = Quiet(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{httpd.server_address[1]}"


def main() -> int:
    base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else serve_out()
    SHOTS.mkdir(parents=True, exist_ok=True)
    problems = 0
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for tag, (w, h) in SIZES.items():
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
            for path in PAGES:
                page = ctx.new_page()
                errors: list[str] = []
                page.on("console", lambda m, e=errors: e.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda ex, e=errors: e.append(str(ex)))
                page.goto(base + path, wait_until="networkidle")
                # 늦게 불러오는 그림(loading=lazy)까지 뜨게 끝까지 내렸다가 올라온다
                page.evaluate("""async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); }""")
                page.wait_for_load_state("networkidle")
                page.wait_for_timeout(300)
                over = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                broken = page.evaluate("[...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.src)")
                name = (path.strip("/").replace("/", "_") or "home") + f"_{tag}.png"
                for _ in range(3):  # 긴 화면은 가끔 한 번에 안 찍혀서 다시 시도한다
                    try:
                        page.screenshot(path=str(SHOTS / name), full_page=True)
                        break
                    except Exception:
                        page.wait_for_timeout(500)
                # 404 페이지는 서버가 404 를 돌려주는 게 정상이라 그 오류는 세지 않는다
                errs = [e for e in errors if not ("404" in e and path == "/no-such-page/")]
                bad = over > 0 or broken or errs
                problems += bool(bad)
                print(f"{'!!' if bad else 'ok'} {tag:4} {path:22} 가로넘침={over}px 깨진이미지={len(broken)} 오류={errs[:2]}")
                page.close()
            ctx.close()
        browser.close()
    print("문제 있는 화면:", problems)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
