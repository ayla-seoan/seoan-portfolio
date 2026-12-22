"""발표 영상: 발표 자료(slides/index.html) 화면 + 사이트 둘러보기 녹화에 여자 목소리 발표를 입힌다.

순서: 대본 조각마다 음성(edge-tts, ko-KR-SunHiNeural) → 발표 자료는 자막을 얹어 장면별 그림으로,
      사이트는 음성 길이에 맞춰 녹화(Playwright) → 조각을 이어 붙이고 소리 크기를 맞춘다(ffmpeg).
대본은 실행할 때마다 docs/발표대본_김서안.md 로도 저장한다(영상과 대본이 어긋나지 않게).
쓰는 법: python qa/present_video.py <출력 mp4 경로> [사이트 주소]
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

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1])
BASE = (sys.argv[2] if len(sys.argv) > 2 else "https://ayla-seoan.github.io/seoan-portfolio").rstrip("/")
VOICE, RATE, PITCH = "ko-KR-SunHiNeural", "-2%", "-2Hz"
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1920, 1080

# ("slide", 발표 자료 몇 번째 장(0부터), [(말할 것, 자막)]) / ("site", 제목, [(말할 것, 자막, 화면 동작)])
PARTS = [
    ("slide", 0, [
        ("안녕하세요. 흩어진 문제를 정책과 지표로 정리하는 PO, 김서안입니다. 3차 프로젝트로 만든 포트폴리오 사이트를 발표하겠습니다.",
         "흩어진 문제를 정책과 지표로 정리하는 PO, 김서안입니다"),
    ]),
    ("slide", 1, [
        ("발표는 다섯 부분으로 나눴습니다. 먼저 제가 어떤 사람인지 소개하고, 사이트를 직접 둘러본 다음, 애니웨어 2차 케이스 하나를 깊게 말씀드리겠습니다.",
         "1. 저는 누구인가 → 2. 사이트 둘러보기 → 3. 케이스 하나 깊게"),
        ("이어서 이 사이트를 어떻게 만들었는지, 마지막으로 다음 3주 동안 할 최종 프로젝트를 말씀드리겠습니다.",
         "4. 사이트를 만든 방법 → 5. 다음 3주"),
    ]),
    ("slide", 2, [
        ("저는 애니 팝업 지도 애니웨어를 혼자 기획하고, AI와 함께 만들어 두 번 배포했습니다. 오늘은 이 프로젝트로만 말씀드리겠습니다.",
         "ANI:WHERE를 혼자 기획하고 만들어 두 번 배포"),
        ("이 사이트의 첫 번째 목표는, 채용 담당자가 첫 화면을 30초만 봐도 누구인지, 어떤 직군인지, 무엇을 잘하는지 알게 하는 것이었습니다.",
         "목표: 30초 안에 누구 · 어떤 직군 · 무엇을 잘하는지"),
        ("그래서 첫 화면에는 직군과 한 줄 소개, 강점 세 가지만 두었고, 프로젝트나 이메일까지 세 번 안에 갈 수 있게 했습니다.",
         "첫 화면에는 직군 · 한 줄 소개 · 강점 3개만"),
    ]),
    ("slide", 3, [
        ("강점은 세 가지입니다. 첫째는 문제 정의와 지표 설계입니다. 애니웨어에서 북극성 지표를 칠십 퍼센트에서 팔십오 점 사 퍼센트까지 올렸습니다.",
         "01 문제 정의와 지표 설계 · 북극성 지표 70.0% → 85.4%"),
        ("둘째는 예외를 정책으로 만드는 일입니다. 2차에서 예외 상황 열아홉 가지를 정책과 화면으로 막았고, 1차에서는 개인정보 다섯 종류가 저장되지 않게 막았습니다.",
         "02 예외를 정책으로 · 예외 19가지 · 개인정보 5종 저장 차단"),
        ("셋째는 AI로 만들고 원자료로 확인하는 방식입니다. 클로드 코드로 서비스를 두 번 배포했고, AI가 틀린 것 예순한 건을 기록해 두었습니다.",
         "03 AI로 만들고 원자료로 확인 · 배포 2번 · AI 실수 61건"),
        ("이 세 가지는 채용 공고 다섯 개로 만든 역량 매트릭스에서 강하다고 판정한 역량들입니다.",
         "세 가지 모두 역량 매트릭스에서 O(강함)"),
    ]),
    ("site", "사이트 둘러보기", [
        ("그럼 사이트를 직접 보겠습니다. 첫 화면을 조금 내리면 프로젝트 세 칸이 나옵니다.",
         "사이트 둘러보기 · 프로젝트 3칸", ("sel", "#projects")),
        ("1차와 2차는 애니웨어 케이스이고, 세 번째 칸은 최종 프로젝트인 애니웨어 업데이트가 들어갈 자리입니다.",
         "1차 · 2차 ANI:WHERE, 3번째 칸은 최종 프로젝트 자리", ("down", 220)),
        ("그 아래 일하는 방식 칸에는 무엇을 포기할지 먼저 정하는 습관과, AI를 쓸 때 지키는 규칙 세 가지를 적었습니다.",
         "일하는 방식: 포기할 것부터 정하기 · AI 규칙 3가지", ("sel", "#about")),
        ("이제 케이스를 하나 열어 보겠습니다. 케이스는 모두 문제, 판단, 과정, 결과, 배운 점, 링크, 이렇게 같은 여섯 칸으로 썼습니다.",
         "케이스는 같은 6칸: 문제 → 판단 → 과정 → 결과 → 배운 점 → 링크", ("click", "a[href*='aniwhere-2']")),
        ("왼쪽 목차로 원하는 칸에 바로 갈 수 있고, 결과 칸에는 숫자마다 원자료가 어디 있는지 작게 적어 두었습니다.",
         "결과 칸: 숫자마다 원자료 위치", ("sel", "#result")),
    ]),
    ("slide", 4, [
        ("이제 이 케이스를 깊게 보겠습니다. 애니웨어는 애니메이션 팝업 스토어와 콜라보 카페 정보를 한곳에 모은 서비스입니다.",
         "ANI:WHERE: 애니 팝업과 콜라보 카페를 한곳에"),
        ("팬들은 이번 주말 어디 갈지 정하려고 평균 두 곳이 넘는 사이트를 오가야 했습니다. 공지 링크가 있는 팝업 백십일 곳 가운데 팔십 퍼센트는 정보가 두 곳 이상에 나뉘어 있었습니다.",
         "팝업 하나의 정보가 평균 2.2곳에 · 80%는 2곳 이상에 나뉨"),
        ("1차 데이터의 삼십 퍼센트는 기간이나 주소 같은 정보가 하나 이상 빠져 있었습니다.",
         "1차 데이터의 30%는 정보가 하나 이상 빠짐"),
    ]),
    ("slide", 5, [
        ("그래서 2차에서는 북극성 지표를 하나만 골랐습니다. 방문 전 정보 완결률입니다. 기간, 주소, 좌표, 참고 링크, 포스터가 모두 있는 팝업의 비율인데요, 사용자가 가도 되는지를 앱 안에서 정할 수 있는지 가장 바로 보여 주는 숫자였습니다.",
         "북극성 지표: 방문 전 정보 완결률"),
        ("할 일은 아홉 개였습니다. 이 문제를 겪는 사용자 비율에 해결 정도를 곱하고, 드는 날로 나눈 값으로 순서를 매겼습니다.",
         "할 일 9개의 순서: (겪는 사용자 비율 × 해결 정도) ÷ 드는 날"),
        ("메일 알림처럼 원칙과 맞지 않는 건 뺐고, 로그인은 기기를 바꾸면 북마크가 사라진다는 문제가 나와서 처음 계획과 달리 넣었습니다.",
         "뺀 것: 메일 알림 · 바꾼 것: 로그인 넣음"),
    ]),
    ("slide", 6, [
        ("만드는 일은 AI와 나눴습니다. 데이터베이스 이전, 말로 묻는 검색, 자동 테스트 열네 개는 AI가 만들었고, 지표의 정의와 예외 정책은 제가 정했습니다.",
         "AI가 한 것 / 제가 정한 것"),
        ("AI가 틀린 것도 잡았습니다. 리드미에는 공지 칸 채우기를 오픈에이아이가 한다고 적혀 있었는데, 실제 코드는 규칙 기반이었습니다. 코드와 실행 기록을 맞춰 보고 문서를 고쳤습니다.",
         "AI 실수: 문서는 OpenAI, 실제 코드는 규칙 → 문서를 고침"),
    ]),
    ("slide", 7, [
        ("결과입니다. 정보 완결률은 칠십 퍼센트에서 팔십오 점 사 퍼센트로 올라 목표를 넘겼습니다. 팬 서른네 명과 사용자 테스트를 했고, 과업 성공률은 구십이 점 육 퍼센트였습니다.",
         "완결률 70.0% → 85.4% · 사용자 테스트 34명 · 성공률 92.6%"),
        ("에이비 테스트로 팝업 하나 찾는 시간도 비교했습니다. 평소 방법으로는 사백구 초쯤, 애니웨어로는 백삼십팔 초쯤 걸렸습니다.",
         "A/B: 팝업 하나 찾는 시간 409.4초 → 138.4초"),
        ("나빠진 숫자도 그대로 보여 드립니다. 공지 칸 채우기를 AI에서 규칙으로 바꾸면서 카페명 인식은 백 퍼센트에서 칠십일 퍼센트로 떨어졌습니다.",
         "나빠진 숫자: 카페명 인식 100% → 71%"),
        ("첫 과업 목표였던 육십 초에도 못 미쳤고, 평소보다 편하다는 점수는 오 점 만점에 삼 점이었습니다. 이 아쉬운 숫자들이 최종 프로젝트의 출발점입니다.",
         "목표 60초 미달 · 평소보다 편함 3.0/5 → 최종 프로젝트의 출발점"),
    ]),
    ("slide", 8, [
        ("이 사이트는 규칙을 파일로 먼저 정하고 만들었습니다. 색은 세 개만 쓰기로 디자인 파일에 적고, 실제로 쓰인 색을 세어 세 개뿐인지 확인했습니다. 나빠진 숫자는 빨간색 대신 점선으로, 숨기지 않고 같은 무게로 보이게 했습니다.",
         "DESIGN.md: 색 3개만 · 나빠진 숫자도 같은 무게로"),
        ("넓은 화면과 휴대폰 화면은 자동으로 찍어서 점검했습니다. 자동 검사는 문제 0건이었지만, 직접 보니 어색한 곳이 다섯 군데 있어서 고쳤습니다.",
         "스크린샷 점검: 자동 검사 0건, 직접 보고 5곳 고침"),
        ("숫자도 하나씩 원자료와 맞춰 봤습니다. 1차 발표 때 보여 드린 A/B 숫자는 참가자 원자료가 남아 있지 않아서 케이스에서 뺐습니다.",
         "1차 발표의 A/B 숫자는 원자료가 없어 뺌"),
    ]),
    ("slide", 9, [
        ("이제 다음 3주 이야기입니다. 관심 있는 모빌리티 공고 다섯 개에서 자주 나온 역량 다섯 가지를 뽑아, 제 증거로 판정했습니다.",
         "공고 5개 → 역량 5개 × 증거"),
        ("문제 정의, 예외 정책, 사용자 데이터 검증, 생성형 AI는 행동과 숫자가 있어서 강함으로 봤습니다.",
         "O(강함): 문제 정의 · 예외 정책 · 사용자 데이터 검증 · 생성형 AI"),
        ("비어 있는 칸은 하나, 출시 후 지표로 개선하는 경험입니다. 고칠 곳은 찾았지만, 업데이트를 내보내고 이용 지표로 전후를 비교한 기록은 아직 없습니다.",
         "X(없음): 출시 후 지표로 개선"),
    ]),
    ("slide", 10, [
        ("그래서 최종 프로젝트는 애니웨어 업데이트로 정했습니다. 사용자 테스트와 에이비 테스트는 끝났으니, 거기서 나온 결과로 서비스를 고쳐 내보내겠습니다.",
         "최종 프로젝트: ANI:WHERE 업데이트"),
        ("1주차에는 막힌 곳을 고칩니다. 공식 공지 링크를 위로 올리고, 캘린더를 지도 밖으로 꺼내 팔로우한 팝업이 바로 보이게 하고, 이번 주말 버튼 하나로 찾을 수 있게 하겠습니다.",
         "1주차: 공지 링크 · 캘린더 · '이번 주말' 버튼"),
        ("2주차에는 사용자들이 가장 많이 바란 작품별 모아보기와, 특전과 굿즈 소진 표시를 넣겠습니다.",
         "2주차: 작품별 모아보기 · 특전·굿즈 소진 표시"),
        ("3주차에는 출시 전 1주와 출시 후 2주의 이용 기록을 비교합니다. 공지 링크를 누른 비율, 팔로우한 뒤 캘린더를 연 비율, 그리고 첫 화면에서 상세까지 걸린 시간이 육십 초 안으로 들어오는지 보겠습니다.",
         "3주차: 출시 전 1주 vs 출시 후 2주 · 목표 60초 이하"),
        ("결과가 예상과 다르게 나와도 그대로 쓰겠습니다. 그 이유가 최종 케이스의 배운 점이 될 겁니다.",
         "결과가 예상과 달라도 그대로 씁니다"),
    ]),
    ("slide", 11, [
        ("숫자는 원자료와 함께, 빈칸은 빈칸이라고 적는 것. 이 사이트를 만들면서 지킨 원칙입니다. 사이트와 깃허브 주소는 화면에 적어 두었습니다. 들어 주셔서 감사합니다.",
         "숫자는 원자료와 함께, 빈칸은 빈칸이라고 · 감사합니다"),
    ]),
]

SECTION_TITLES = {0: "인사", 1: "발표 순서", 2: "1. 저는 누구인가", 3: "1. 강점 3개", 4: "3. 케이스: 문제",
                  5: "3. 케이스: 판단", 6: "3. 케이스: 과정", 7: "3. 케이스: 결과", 8: "4. 사이트를 만든 방법",
                  9: "5. 다음 3주: 역량 매트릭스", 10: "5. 다음 3주: 최종 프로젝트", 11: "마무리"}

CAP_CSS = ("position:absolute;left:50%;bottom:SIZE_Bpx;transform:translateX(-50%);z-index:9999;max-width:88%;"
           "background:rgba(25,31,40,.92);color:#fff;font:700 SIZEpx/1.45 'Pretendard Variable',Pretendard,'Malgun Gothic',sans-serif;"
           "padding:12px 26px;border-radius:14px;text-align:center;letter-spacing:-.01em;pointer-events:none")

SITE_CAP_JS = """
window.__cap = (t) => {
  let el = document.getElementById('__cap');
  if (!el) { el = document.createElement('div'); el.id = '__cap'; el.style.cssText = CSS.replace('absolute','fixed'); document.body.appendChild(el); }
  el.textContent = t; el.style.opacity = t ? 1 : 0;
};
"""


def run(args):
    subprocess.run([FF, "-y", "-loglevel", "error", *map(str, args)], check=True)


def duration(path):
    err = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True, errors="ignore").stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


async def voices(items):
    for text, path in items:
        await edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH).save(str(path))


def write_script_md():
    lines = ["# 3차 발표 대본: 김서안 · PO", "",
             "발표 영상(`3차발표영상_김서안.mp4`)에서 여자 목소리가 읽는 문장 그대로입니다. 괄호 안은 화면 자막입니다.", ""]
    for kind, key, chunks in PARTS:
        title = SECTION_TITLES[key] if kind == "slide" else f"2. {key}"
        lines += [f"## {title}", ""]
        for c in chunks:
            lines += [f"{c[0]}", f"(자막: {c[1]})", ""]
    (ROOT / "docs" / "발표대본_김서안.md").write_text("\n".join(lines), encoding="utf-8")


def smooth_scroll(page, to_y, ms=1500):
    page.evaluate(
        """([y, ms]) => new Promise(r => { const s = window.scrollY, d = y - s, t0 = performance.now();
        const f = (t) => { const k = Math.min(1, (t - t0) / ms); const e = k < .5 ? 2*k*k : 1 - Math.pow(-2*k + 2, 2) / 2;
        window.scrollTo(0, s + d * e); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); })""",
        [to_y, ms])


def act(page, kind, arg):
    if kind == "down":
        smooth_scroll(page, page.evaluate("window.scrollY") + arg)
    elif kind == "sel":
        y = page.evaluate(f"document.querySelector('{arg}').getBoundingClientRect().top + window.scrollY - 72")
        smooth_scroll(page, y, 1700)
    elif kind == "click":
        page.click(arg)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(300)


def slide_segments(p, tmp, jobs):
    """발표 자료의 각 장에 자막을 얹어 찍고, 음성과 합쳐 조각 영상을 만든다."""
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": W, "height": H})
    pg.goto((ROOT / "slides" / "index.html").as_uri(), wait_until="networkidle")
    pg.wait_for_timeout(800)
    css = CAP_CSS.replace("SIZE_B", "70").replace("SIZE", "30")
    secs = pg.query_selector_all("section.s")
    for job in jobs:
        sec = secs[job["slide"]]
        sec.evaluate("(el, [t, css]) => { let c = el.querySelector('#__cap'); if (!c) { c = document.createElement('div'); c.id='__cap'; c.style.cssText = css; el.appendChild(c); } c.textContent = t; }",
                     [job["cap"], css])
        png = tmp / f"{job['id']}.png"
        sec.screenshot(path=str(png))
        dur = job["dur"] + job["pad"]
        run(["-loop", "1", "-framerate", "30", "-i", png, "-i", job["mp3"], "-filter_complex",
             f"[0:v]scale={W}:{H},format=yuv420p[v];[1:a]adelay=250|250,apad,aformat=sample_rates=48000:channel_layouts=stereo[a]",
             "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}", "-c:v", "libx264", "-tune", "stillimage", "-r", "30",
             "-c:a", "aac", "-b:a", "160k", tmp / f"{job['id']}.mp4"])
    b.close()


def site_segment(p, tmp, idx, chunks, clips):
    vw, vh = 1600, 900
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": vw, "height": vh}, record_video_dir=str(tmp / f"rec{idx}"),
                        record_video_size={"width": vw, "height": vh})
    css = CAP_CSS.replace("SIZE_B", "30").replace("SIZE", "24")
    ctx.add_init_script(f"const CSS = {css!r};" + SITE_CAP_JS)
    page = ctx.new_page()
    t0 = time.monotonic()
    page.goto(BASE + "/", wait_until="networkidle")
    page.wait_for_timeout(600)
    starts = []
    for (say, cap, (kind, arg)), clip in zip(chunks, clips):
        start = time.monotonic()
        starts.append(start - t0)
        page.evaluate("t => window.__cap(t)", cap)
        act(page, kind, arg)
        page.evaluate("t => window.__cap(t)", cap)
        left = clip["dur"] + 0.5 - (time.monotonic() - start)
        if left > 0:
            page.wait_for_timeout(int(left * 1000))
    end = time.monotonic() - t0
    video = page.video
    ctx.close()
    b.close()
    raw = Path(video.path())
    cut = max(0.0, starts[0] - 0.3)
    args, chains = ["-ss", f"{cut:.2f}", "-i", raw], []
    for k, (clip, at) in enumerate(zip(clips, starts), start=1):
        args += ["-i", clip["path"]]
        ms = int(max(0, at - cut + 0.15) * 1000)
        chains.append(f"[{k}:a]adelay={ms}|{ms},aformat=sample_rates=48000:channel_layouts=stereo[a{k}]")
    mix = "".join(f"[a{k}]" for k in range(1, len(clips) + 1))
    filt = (f"[0:v]fps=30,scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p[v];" + ";".join(chains)
            + f";{mix}amix=inputs={len(clips)}:normalize=0[a]")
    out = tmp / f"site{idx}.mp4"
    run(args + ["-filter_complex", filt, "-map", "[v]", "-map", "[a]", "-t", f"{end - cut:.2f}",
                "-c:v", "libx264", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "160k", out])
    return out


def main():
    write_script_md()
    tmp = Path(tempfile.mkdtemp())
    todo, plan = [], []
    for pi, (kind, key, chunks) in enumerate(PARTS):
        clips = []
        for ci, c in enumerate(chunks):
            path = tmp / f"p{pi:02d}c{ci:02d}.mp3"
            todo.append((c[0], path))
            clips.append({"path": path})
        plan.append((kind, key, chunks, clips))
    asyncio.run(voices(todo))
    segments = []
    with sync_playwright() as p:
        jobs = []
        for pi, (kind, key, chunks, clips) in enumerate(plan):
            for c in clips:
                c["dur"] = duration(c["path"])
            if kind == "slide":
                for ci, (chunk, clip) in enumerate(zip(chunks, clips)):
                    last = ci == len(chunks) - 1
                    job = {"id": f"s{pi:02d}_{ci:02d}", "slide": key, "cap": chunk[1], "mp3": clip["path"],
                           "dur": clip["dur"], "pad": 1.0 if last else 0.55}
                    jobs.append(job)
                    segments.append(tmp / f"{job['id']}.mp4")
            else:
                segments.append(("site", pi, chunks, clips))
        slide_segments(p, tmp, jobs)
        segments = [site_segment(p, tmp, s[1], s[2], s[3]) if isinstance(s, tuple) else s for s in segments]
    listing = tmp / "list.txt"
    listing.write_text("".join(f"file '{s.as_posix()}'\n" for s in segments), encoding="utf-8")
    joined = tmp / "joined.mp4"
    run(["-f", "concat", "-safe", "0", "-i", listing, "-c:v", "libx264", "-crf", "20", "-r", "30",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", joined])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    run(["-i", joined, "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-c:a", "aac", "-b:a", "160k",
         "-movflags", "+faststart", OUT])
    shutil.rmtree(tmp, ignore_errors=True)
    print("ok", OUT, f"{duration(OUT):.1f}s")


if __name__ == "__main__":
    main()
