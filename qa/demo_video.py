"""시연 영상(약 1분 40초)을 자동으로 찍는다: 넓은 화면 흐름 + 휴대폰 흐름, 화면 아래 자막.

쓰는 법: python qa/demo_video.py <출력 mp4 경로> [사이트 주소]
필요: playwright, imageio-ffmpeg (mp4 로 바꿀 때)
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import imageio_ffmpeg
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
BASE = (sys.argv[2] if len(sys.argv) > 2 else "https://ayla-seoan.github.io/seoan-portfolio").rstrip("/")

CAPTION_JS = """
window.__cap = (t) => {
  let el = document.getElementById('__cap');
  if (!el) {
    el = document.createElement('div'); el.id = '__cap';
    el.style.cssText = 'position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:9999;max-width:88%;' +
      'background:rgba(25,31,40,.92);color:#fff;font:700 20px/1.45 Pretendard,"Malgun Gothic",sans-serif;' +
      'padding:12px 22px;border-radius:12px;text-align:center;letter-spacing:-.01em;pointer-events:none;transition:opacity .2s';
    document.body.appendChild(el);
  }
  el.textContent = t; el.style.opacity = t ? 1 : 0;
};
"""


def smooth_scroll(page, to_y=None, selector=None, ms=1600):
    if selector:
        to_y = page.evaluate(f"document.querySelector('{selector}').getBoundingClientRect().top + window.scrollY - 72")
    page.evaluate(
        """([y, ms]) => new Promise(r => { const s = window.scrollY, d = y - s, t0 = performance.now();
        const f = (t) => { const k = Math.min(1, (t - t0) / ms); const e = k < .5 ? 2*k*k : 1 - Math.pow(-2*k + 2, 2) / 2;
        window.scrollTo(0, s + d * e); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); })""",
        [to_y, ms],
    )


def cap(page, text, wait=2600):
    page.evaluate("t => window.__cap(t)", text)
    page.wait_for_timeout(wait)


def desktop(p, folder):
    ctx = p.chromium.launch().new_context(viewport={"width": 1280, "height": 720}, record_video_dir=folder,
                                          record_video_size={"width": 1280, "height": 720})
    ctx.add_init_script(CAPTION_JS)
    pg = ctx.new_page()
    pg.goto(BASE + "/", wait_until="networkidle"); pg.wait_for_timeout(600)
    cap(pg, "PM 김서안의 포트폴리오 — 첫 화면에 직군 · 한 줄 소개 · 강점 3개", 3800)
    smooth_scroll(pg, 420); cap(pg, "강점마다 원자료가 있는 숫자를 하나씩 붙였습니다", 3200)
    smooth_scroll(pg, selector="#projects"); cap(pg, "프로젝트 카드 3칸 — 1차 · 2차 ANI:WHERE, 세 번째는 4차에 채웁니다", 3600)
    pg.click("a[href*='aniwhere-2']"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(500)
    cap(pg, "케이스 2 — 가도 되는지 1분 안에 판단하게 (ANI:WHERE 2차)", 3000)
    smooth_scroll(pg, 560); cap(pg, "모든 케이스는 문제 → 판단 → 과정 → 결과 → 배운 점 → 링크 순서", 3200)
    smooth_scroll(pg, selector="#decision"); cap(pg, "북극성 지표 하나를 고르고, 할 일 9개를 그 지표로 줄 세웠습니다", 3400)
    smooth_scroll(pg, selector="#process"); cap(pg, "AI가 한 것과 내가 결정한 것을 나눠 적었습니다", 3200)
    smooth_scroll(pg, selector="#result", ms=1800); cap(pg, "결과: 완결률 70.0% → 85.4% · 숫자마다 원자료 위치", 3400)
    smooth_scroll(pg, pg.evaluate("window.scrollY") + 380); cap(pg, "나빠진 숫자(카페명 100% → 71%)와 아직 못 잰 것도 그대로 둡니다", 3800)
    smooth_scroll(pg, selector="#links"); cap(pg, "링크: 공개 웹 · GitHub · PRD · 위임 로그", 2600)
    pg.goto(BASE + "/#career", wait_until="networkidle"); pg.wait_for_timeout(400)
    cap(pg, "경력 하이라이트 — Evolution · Coway · GreenCar", 3200)
    smooth_scroll(pg, selector="#contact"); cap(pg, "연락하기 — 첫 화면에서 3번 안에", 2800)
    pg.goto(BASE + "/process/", wait_until="networkidle"); pg.wait_for_timeout(400)
    cap(pg, "이 사이트를 만든 방법 — AI 사용 지도", 2800)
    smooth_scroll(pg, 900, ms=2000); cap(pg, "스크린샷으로 찾아 고친 것 · 숫자를 원자료와 대조해 뺀 것", 3600)
    cap(pg, "", 300)
    video = pg.video
    ctx.close()
    return Path(video.path())


def mobile(p, folder):
    ctx = p.chromium.launch().new_context(viewport={"width": 390, "height": 720}, device_scale_factor=1, is_mobile=True,
                                          has_touch=True, record_video_dir=folder, record_video_size={"width": 390, "height": 720})
    ctx.add_init_script(CAPTION_JS.replace("font:700 20px", "font:700 15px").replace("bottom:28px", "bottom:18px"))
    pg = ctx.new_page()
    pg.goto(BASE + "/", wait_until="networkidle"); pg.wait_for_timeout(600)
    cap(pg, "휴대폰 화면 (390px)", 2600)
    smooth_scroll(pg, selector="#projects", ms=1800); cap(pg, "카드는 한 줄에 하나씩", 2400)
    pg.click("a[href*='aniwhere-1']"); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(500)
    cap(pg, "케이스 1도 휴대폰에서 깨지지 않게", 2400)
    smooth_scroll(pg, selector="#process", ms=2200); cap(pg, "화면 그림 · 표 · 숫자 상자가 세로로", 2600)
    smooth_scroll(pg, selector="#links", ms=2000); cap(pg, "링크도 누르기 쉬운 크기로", 2400)
    cap(pg, "", 300)
    video = pg.video
    ctx.close()
    return Path(video.path())


def main():
    tmp = Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        d = desktop(p, tmp / "d")
        m = mobile(p, tmp / "m")
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # 넓은 화면 영상 + 휴대폰 영상(가운데 놓고 양옆 흰 여백)을 이어 붙여 mp4 로
    subprocess.run([
        ff, "-y", "-loglevel", "error", "-i", str(d), "-i", str(m), "-filter_complex",
        "[0:v]fps=30,scale=1280:720,setsar=1[a];[1:v]fps=30,pad=1280:720:(ow-iw)/2:0:white,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]",
        "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", "-movflags", "+faststart", str(OUT),
    ], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    dur = subprocess.run([ff, "-i", str(OUT)], capture_output=True, text=True, errors="ignore").stderr
    print("ok", OUT, [l.strip() for l in dur.splitlines() if "Duration" in l])


if __name__ == "__main__":
    main()
