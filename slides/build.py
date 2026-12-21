"""발표 자료 HTML → PDF (1920x1080) + 미리보기 PNG. 쓰는 법: python slides/build.py <출력 PDF 경로>"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

here = Path(__file__).resolve().parent
out = Path(sys.argv[1])
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto((here / "index.html").as_uri(), wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.pdf(path=str(out), width="1920px", height="1080px", print_background=True)
    prev = here / "preview"
    prev.mkdir(exist_ok=True)
    for i, el in enumerate(pg.query_selector_all("section.s"), 1):
        el.screenshot(path=str(prev / f"{i:02d}.png"))
    b.close()
print("ok", out)
