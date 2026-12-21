"""목소리 해설이 들어간 시연 영상을 만든다 (넓은 화면 → 휴대폰, 화면 아래 자막).

순서: 장면마다 대본을 음성으로 만든다(edge-tts, 여자 목소리 ko-KR-SunHiNeural)
      → 음성 길이에 맞춰 화면을 녹화한다(Playwright) → 음성을 장면 시작 시각에 맞춰 붙인다(ffmpeg).
쓰는 법: python qa/demo_video.py <출력 mp4 경로> [사이트 주소]
필요: playwright, edge-tts, imageio-ffmpeg
"""
import asyncio
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import edge_tts
import imageio_ffmpeg
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
BASE = (sys.argv[2] if len(sys.argv) > 2 else "https://ayla-seoan.github.io/seoan-portfolio").rstrip("/")
VOICE, RATE, PITCH = "ko-KR-SunHiNeural", "-4%", "-2Hz"
FF = imageio_ffmpeg.get_ffmpeg_exe()

# (말할 것: 말하듯 쓴 대본, 화면 자막: 짧게, 화면 동작)
DESKTOP = [
    ("안녕하세요, 김서안입니다. 흩어진 문제를 정책과 지표로 정리하는 PO예요.",
     "김서안 · 흩어진 문제를 정책과 지표로 정리하는 PO", ("start", None)),
    ("첫 화면에는 제가 잘하는 세 가지를 올려 뒀어요. 하나마다 근거가 되는 숫자를 붙였고요.",
     "강점 3개, 하나마다 근거 숫자", ("y", 430)),
    ("프로젝트는 세 칸이에요. 1차와 2차는 애니 팝업 지도, 애니웨어고요. 마지막 칸은 테스트 결과로 애니웨어를 업데이트하는 최종 프로젝트 자리예요.",
     "프로젝트 3칸: 1차·2차 ANI:WHERE, 최종은 ANI:WHERE 업데이트", ("sel", "#projects")),
    ("2차 케이스를 열어 볼게요. 팝업에 가기 전에 가도 되는지를 1분 안에 정할 수 있게 하는 게 목표였어요.",
     "케이스 2: 가도 되는지 1분 안에 판단하게", ("click", "a[href*='aniwhere-2']")),
    ("케이스는 전부 같은 순서로 썼어요. 문제, 제 판단, 과정, 결과, 배운 점, 그리고 링크요.",
     "문제 → 판단 → 과정 → 결과 → 배운 점 → 링크", ("y", 560)),
    ("할 일이 아홉 개나 있었는데요, 북극성 지표부터 하나 정하고 그걸 기준으로 순서를 매겼어요.",
     "북극성 지표 하나로 할 일 9개의 순서를 정함", ("sel", "#decision")),
    ("코드는 AI가 짜고, 뭘 남기고 뺄지는 제가 정했어요. 그 둘을 나눠서 적어 뒀고요.",
     "AI가 한 것 / 제가 정한 것", ("sel", "#process")),
    ("결과예요. 정보 완결률은 칠십 퍼센트에서 팔십오 점 사 퍼센트로 올랐어요. 팬 서른네 명이랑 테스트도 했는데요, 과업 성공률이 구십이 점 육 퍼센트였고, 팝업 하나 찾는 데 평소엔 사백구 초쯤 걸리던 게 백삼십팔 초로 줄었어요.",
     "완결률 70.0% → 85.4% · 성공률 92.6% · 409.4초 → 138.4초", ("sel", "#result")),
    ("그래도 목표였던 육십 초에는 못 미쳤어요. 이렇게 아쉬운 숫자랑 나빠진 숫자도 빼지 않고 적어 뒀고요, 이건 최종 프로젝트에서 고칠 거예요.",
     "목표 60초는 미달 · 아쉬운 숫자도 그대로 → 최종 프로젝트에서", ("down", 520)),
    ("맨 아래에는 깃허브, 서비스 주소, 시연 영상 링크가 있어요.",
     "링크: GitHub · 서비스 주소 · 시연 영상", ("sel", "#links")),
    ("경력은 팔 년 구 개월이에요. 모빌리티랑 렌탈, 글로벌 서비스를 기획하고 운영해 왔어요.",
     "경력 8년 9개월: Evolution · Coway · GreenCar", ("goto", "/#career")),
    ("연락은 이메일이나 깃허브로 주시면 돼요.",
     "연락: 이메일 · GitHub", ("sel", "#contact")),
    ("이 사이트를 어떻게 만들었는지도 따로 정리했어요. AI한테 맡긴 것과 제가 정한 걸 표로 나눴고요,",
     "이 사이트를 만든 방법: AI 사용 지도", ("goto", "/process/")),
    ("스크린샷 보면서 고친 것, 숫자를 원자료랑 맞춰 보다가 뺀 것까지 남겨 뒀어요.",
     "스크린샷으로 고친 것 · 원자료와 안 맞아 뺀 숫자", ("y", 900)),
]
MOBILE = [
    ("휴대폰에서도 한번 볼게요.", "휴대폰 화면 (390px)", ("start", None)),
    ("카드는 한 줄에 하나씩 쌓이고요.", "카드는 한 줄에 하나씩", ("sel", "#projects")),
    ("케이스 페이지도 작은 화면에서 안 깨지게 다듬었어요.", "케이스도 휴대폰에서 깨지지 않게", ("click", "a[href*='aniwhere-1']")),
    ("그림이랑 표, 숫자 상자가 세로로 차례차례 이어져요.", "그림 · 표 · 숫자 상자가 세로로", ("sel", "#process")),
    ("링크도 손가락으로 누르기 편한 크기로 맞췄어요. 끝까지 봐 주셔서 감사합니다.", "링크는 누르기 쉬운 크기로 · 감사합니다", ("sel", "#links")),
]

CAPTION_JS = """
window.__cap = (t) => {
  let el = document.getElementById('__cap');
  if (!el) {
    el = document.createElement('div'); el.id = '__cap';
    el.style.cssText = 'position:fixed;left:50%;bottom:BOTTOMpx;transform:translateX(-50%);z-index:9999;max-width:90%;' +
      'background:rgba(25,31,40,.92);color:#fff;font:700 SIZEpx/1.45 Pretendard,"Malgun Gothic",sans-serif;' +
      'padding:10px 20px;border-radius:12px;text-align:center;letter-spacing:-.01em;pointer-events:none';
    document.body.appendChild(el);
  }
  el.textContent = t; el.style.opacity = t ? 1 : 0;
};
"""


def duration(path):
    err = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True, errors="ignore").stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


async def make_voice(text, path):
    await edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH).save(str(path))


def smooth_scroll(page, to_y, ms=1500):
    page.evaluate(
        """([y, ms]) => new Promise(r => { const s = window.scrollY, d = y - s, t0 = performance.now();
        const f = (t) => { const k = Math.min(1, (t - t0) / ms); const e = k < .5 ? 2*k*k : 1 - Math.pow(-2*k + 2, 2) / 2;
        window.scrollTo(0, s + d * e); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); })""",
        [to_y, ms],
    )


def act(page, kind, arg):
    if kind == "y":
        smooth_scroll(page, arg)
    elif kind == "down":
        smooth_scroll(page, page.evaluate("window.scrollY") + arg)
    elif kind == "sel":
        y = page.evaluate(f"document.querySelector('{arg}').getBoundingClientRect().top + window.scrollY - 72")
        smooth_scroll(page, y, 1700)
    elif kind == "click":
        page.click(arg)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(300)
    elif kind == "goto":
        page.goto(BASE + arg, wait_until="networkidle")
        page.wait_for_timeout(300)


def record(p, folder, scenes, clips, viewport, mobile=False):
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport=viewport, is_mobile=mobile, has_touch=mobile,
                              record_video_dir=folder, record_video_size=viewport)
    js = CAPTION_JS.replace("BOTTOM", "18" if mobile else "26").replace("SIZE", "15" if mobile else "20")
    ctx.add_init_script(js)
    page = ctx.new_page()
    t0 = time.monotonic()
    page.goto(BASE + "/", wait_until="networkidle")
    page.wait_for_timeout(700)
    starts = []
    for (say, cap, (kind, arg)), clip in zip(scenes, clips):
        start = time.monotonic()
        starts.append(start - t0)
        page.evaluate("t => window.__cap(t)", cap)  # 자막은 장면이 시작될 때 (페이지가 바뀌면 다시)
        if kind != "start":
            act(page, kind, arg)
            page.evaluate("t => window.__cap(t)", cap)
        left = clip["dur"] + 0.45 - (time.monotonic() - start)
        if left > 0:
            page.wait_for_timeout(int(left * 1000))
    page.evaluate("t => window.__cap(t)", "")
    page.wait_for_timeout(600)
    video = page.video
    ctx.close()
    browser.close()
    return Path(video.path()), starts


def main():
    tmp = Path(tempfile.mkdtemp())
    clips = {"d": [], "m": []}
    for key, scenes in (("d", DESKTOP), ("m", MOBILE)):
        for i, (say, _, _) in enumerate(scenes):
            path = tmp / f"{key}{i:02d}.mp3"
            asyncio.run(make_voice(say, path))
            clips[key].append({"path": path, "dur": duration(path)})
    with sync_playwright() as p:
        dv, dstarts = record(p, tmp / "d", DESKTOP, clips["d"], {"width": 1280, "height": 720})
        mv, mstarts = record(p, tmp / "m", MOBILE, clips["m"], {"width": 390, "height": 720}, mobile=True)
    # 1) 화면: 넓은 화면 + 휴대폰(가운데, 양옆 흰 여백) 이어 붙이기
    silent = tmp / "silent.mp4"
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(dv), "-i", str(mv), "-filter_complex",
                    "[0:v]fps=30,scale=1280:720,setsar=1[a];[1:v]fps=30,pad=1280:720:(ow-iw)/2:0:white,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]",
                    "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22", str(silent)], check=True)
    # 2) 음성: 장면 시작 시각에 맞춰 늦춰서 섞기 (넓은 화면 영상 길이만큼 휴대폰 쪽을 밀어 줌)
    dlen = duration(dv)
    items = [(c["path"], s) for c, s in zip(clips["d"], dstarts)] + [(c["path"], dlen + s) for c, s in zip(clips["m"], mstarts)]
    args, chains = [FF, "-y", "-loglevel", "error", "-i", str(silent)], []
    for k, (path, at) in enumerate(items, start=1):
        args += ["-i", str(path)]
        ms = int(max(0, at + 0.15) * 1000)
        chains.append(f"[{k}:a]adelay={ms}|{ms}[a{k}]")
    mix = "".join(f"[a{k}]" for k in range(1, len(items) + 1))
    filt = ";".join(chains) + f";{mix}amix=inputs={len(items)}:normalize=0,loudnorm=I=-16:TP=-1.5[aout]"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(args + ["-filter_complex", filt, "-map", "0:v", "-map", "[aout]", "-c:v", "copy",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(OUT)], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print("ok", OUT, f"{duration(OUT):.1f}s")


if __name__ == "__main__":
    main()
